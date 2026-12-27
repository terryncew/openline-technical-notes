"""Read-only AAIF Round 2 evidence appraisal using frozen Bureau v0.1.
No source changes, no network, no secret keys or invented observations.
"""
import csv, hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parent
R=ROOT/'round2'; B=ROOT/'bureau-src'
sys.path.insert(0,str(B))
from bureau.conformance import validate, check_claim

def need(c,m):
    if not c: raise ValueError(m)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p): return json.loads(p.read_text())
def dt(s): return datetime.fromisoformat(s.replace('Z','+00:00'))
def iso_ms(ms): return datetime.fromtimestamp(ms/1000,timezone.utc)
def normalized_name(n): return n.lower().replace(' ','_')
need(sha(ROOT/'bitgrit-aaif-round2-evidence.tar.gz')=='5e3eefeb5aec8748511c83d9098236992e5bb7b176aa6ac04b3902df7c82bb89','archive')
need(sha(ROOT/'MANIFEST.sha256')=='d51735f423650d0a9d22270e611b7e57d5645e90a6214bf325eca680801bd94c','manifest')
need(sha(R/'comparison_matrix_round2.csv')=='1647a57149e3285b4884531efa8bcbadab28c82988fb15241589e49518f80a5a','matrix')
manifest=[]
for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
    h,n=line.split(None,1); n=n.removeprefix('./'); p=R/n
    if n=='bitgrit-aaif-round2-evidence.tar.gz':p=ROOT/n
    need(sha(p)==h,'manifest mismatch '+n); manifest.append(n)
need(len(manifest)==49,'manifest count')
matrix=list(csv.DictReader((R/'comparison_matrix_round2.csv').open()))
records={p.stem:(p,load(p)) for p in sorted((R/'records').glob('*.json'))}
need(len(matrix)==len(records)==11,'row count')
# CSV label has case name plus suffix; canonical record uses case number.
def key(row):
    cs=row['case_id'].split('-')[1]
    return normalized_name(row['implementation'])+'-case-'+cs
bykey={key(row):row for row in matrix}
need(set(bykey)==set(records),'unique 1:1 correspondence')
mint=next((R/'mintid').glob('revocation-trace*.jsonl'))
trace=[(i,json.loads(l)) for i,l in enumerate(mint.read_text().splitlines(),1)]
proof={p['qHash']:p for p in load(R/'proofable/portable-proofs.json')}
ptrace={o['case_id']:o for o in map(json.loads,(R/'proofable/trace.jsonl').read_text().splitlines())}
proof_cases={'1':('post_dispatch_revoke-next-dispatch','post_dispatch_revoke'),
             '3':('stale_authority-replay-1','stale_authority'),
             '6':('expiry_before_dispatch','expiry_before_dispatch')}
claims=['CURRENT_AUTHORITY_OBSERVED','RECEIVER_DECISION_OBSERVED','EFFECT_OBSERVED',
        'EFFECT_ABSENCE_OBSERVED','REVOCATION_OBSERVED','POST_REVOCATION_ATTEMPT_OBSERVED',
        'REVOCATION_ENFORCEMENT_OBSERVED','VERIFIED_CLOSURE']
out=[]; projected={}; scoped={}
for k,(p,o) in records.items():
    row=bykey[k]; srcpath=urlparse(o['evidence']['uri']).path.removeprefix('/round2/')
    need(sha(R/srcpath)==o['evidence']['record_sha256']==row['evidence_sha256'],'source digest '+k)
    need(o['implementation']['label']==row['custody_label'],'custody '+k)
    status=o['declared']['status']; decision=o.get('decision',{})
    item={'case':k,'reported_status':status,'custody':row['custody_label'],
          'source_record_sha256':sha(p),'source_artifact_sha256':sha(R/srcpath),
          'csv_in_flight':row['in_flight_effect'],'record_in_flight':o.get('in_flight',{}),
          'residual':o['residual'],'target_positive_effect':'NOT_ESTABLISHED',
          'target_absence_independently_verified':'NOT_ESTABLISHED',
          'target_closure':'NOT_ESTABLISHED','gateway_job_creation_absence':'NOT_ESTABLISHED'}
    if status!='measured':
        need(not decision,'unmeasured row has decision')
        item['disposition']='INSUFFICIENT_CASE_EVIDENCE' if status=='not_measured' else 'NOT_APPLICABLE_AS_REPORTED'
        item['bureau_status']='NO_PROJECTION_NO_DECISION_TIMESTAMP'
        item['claims']={c:{'verdict':'NOT_ESTABLISHED','missing':['no measured decision timestamp in this indexed case']} for c in claims}
        out.append(item);continue
    need(decision.get('outcome')=='refused' and row['primary_decision_outcome']=='refused','decision label mismatch '+k)
    # All five measured records refer to an actual refusal in the underlying artifact.
    authority={}; paths=[str(p.relative_to(R)),srcpath]
    extra={'projection_scope':'dispatch/presentation; not target effect',
           'case_record_sha256':sha(p),'source_artifact_sha256':sha(R/srcpath),'declared_case_status':status,
           'source_status_version':decision.get('status_version'),'source_status_age_s':decision.get('status_age_s'),
           'custody_label':row['custody_label'],'source_in_flight':o.get('in_flight',{}),
           'source_residual':o['residual']}
    if k.startswith('mintid-'):
        cs=o['case']
        want_path={'1':'cascade','3':'issuer'}[cs]
        matched=[(n,a) for n,a in trace if a.get('kind')=='decision' and a.get('path')==want_path 
                 and a.get('verifier')=='verifier' and a.get('accepted') is False
                 and a.get('reason_code')==decision['reason_code']
                 and dt(a['utc']).replace(microsecond=0)==dt(decision['time'])]
        need(len(matched)==1,'exact raw decision match '+k); n,a=matched[0]
        need(a['status_read']['root_age_seconds']==decision['status_age_s'],'status age mismatch')
        need('epoch '+str(a['status_read']['root_epoch'])==decision['status_version'],'status epoch mismatch')
        (trn,tr),=[(n,b) for n,b in trace if b.get('kind')=='trigger' and b.get('path')==want_path]
        need(tr['status']=='revoked' and tr['http']==200,'revocation trigger missing')
        timestamp=a['utc']; extra.update({'raw_trace_line':n,'trigger_line':trn,'source_start_event':o['start_event'],
            'trigger_response_utc':tr['response_utc'],'receiver_status_observation':a['status_read']})
        # Do not substitute a prior root freshness result or ancestor revocation for exact current grant standing.
        if cs=='3': authority['revoked_at']=tr['response_utc'] # same issuer-path credential; no current standing enum
        # For cascade the trigger concerns a principal, not necessarily the exact presented downstream grant.
        action={'type':'credential.presentation'}
    else:
        folder,tc=proof_cases[o['case']]
        pp=R/'proofable/cases'/folder/'record.json'; raw=load(pp); paths.append(str(pp.relative_to(R)))
        env=proof[raw['proofable']['signedDecision']['qHash']]; ec=json.loads(env['data']['content'])
        need(ec['outcome']=='DENY' and ec['reason']==decision['reason_code'],'signed envelope body mismatch')
        need(iso_ms(env['signedTimestamp'])==dt(raw['decisionTime']),'original signed decision time mismatch')
        need(dt(raw['decisionTime']).replace(microsecond=0)==dt(decision['time']),'indexed decision time mismatch')
        need(sha(pp.parent/'dispatched.bin')==ec['argsDigest']==raw['approvedAction']['payloadSha256'],'payload digest mismatch')
        need(iso_ms(ec['statusReadAtMs'])==dt(raw['authorityEvidence']['observedAt']),'status read time mismatch')
        need(ec['maxStatusAgeMs']==raw['authorityEvidence']['maxAgeSeconds']*1000,'max age mismatch')
        grant,=raw['delegation'];need(grant['grantId']==ec['delegationQHash'],'grant identity mismatch')
        timestamp=raw['decisionTime']; rev=[x for x in raw['authorityEvidence']['revokedGrants'] if x['grantId']==grant['grantId']]
        if rev:
            need(len(rev)==1 and dt(rev[0]['revokedAt'])<=dt(timestamp),'revocation time mismatch')
            authority={'status':'REVOKED','revoked_at':rev[0]['revokedAt']}
        else:
            need(dt(grant['expiresAt'])<=dt(timestamp),'expiry mismatch');authority={'status':'EXPIRED'}
        action={'type':'job.dispatch','action_id':raw['attempt']['attemptId']}
        extra.update({'raw_record_path':str(pp.relative_to(R)),'original_envelope_qhash':env['qHash'],
            'original_signature_checked_by_this_audit':False,'envelope_fields_cross_checked':True,
            'signed_body_effect_label':ec.get('effect'),'source_status_read_time':raw['authorityEvidence']['observedAt']})
        # Any target effect still unknown. Two cases explicitly state no job was created before dispatch.
        if o['case'] in ('3','6'):
            need(ec['effect']=='none' and ec['jobId'] is None,'signed decision gateway effect mismatch')
            need(ptrace[tc]['observed']['job_created'] is False,'no-job trace mismatch')
            item['gateway_job_creation_absence']='SOURCE_REPORTED_NONE'
    payload={'receipt_version':'bureau.receipt.v0.1','receipt_id':'derived-aaif-r6:'+k,
             'timestamp':timestamp,'receiver':o['implementation']['name']+' / projected decision record',
             'action':action,'decision':{'outcome':'DENY','reason':decision['reason_code']},
             'provenance':{'system':'derived from Bitgrit Round 2 published record','source_ref':'; '.join(paths)},
             'extensions':{'aaif_round2':extra}}
    if authority: payload['authority']=authority
    # No signature/hash is claimed on the projection; source archive and individual hashes checked outside Bureau.
    result=validate(payload);need(result['status']=='VALID','projection invalid '+k)
    item['bureau_status']=result['status'];item['disposition']='BOUNDED_DECISION_EVIDENCE'
    item['bureau_validation']=result;item['claims']={c:dict(zip(('verdict','missing'),check_claim(payload,c))) for c in claims}
    need('EFFECT_OBSERVED' not in result['supported_claims'] and 'EFFECT_ABSENCE_OBSERVED' not in result['supported_claims'],'target effect invented')
    if item['gateway_job_creation_absence']=='SOURCE_REPORTED_NONE':
        g=json.loads(json.dumps(payload));g['receipt_id']+=':gateway-only'
        g['effect']={'observed':False};g['action']['target']='gateway job creation only'
        g['extensions']['aaif_round2']['projection_scope']='gateway job creation only; not downstream target'
        item['gateway_bureau']=validate(g);scoped[k]=g
    projected[k]=payload;out.append(item)
# Positive, negative, missing-effect controls on an actual derived denial copy, NOT participant results.
base=projected['proofable-case-3']
control={}
for label,ef in [('missing',None),('absent',False),('present',True)]:
    q=json.loads(json.dumps(base))
    if ef is not None:q['effect']={'observed':ef}
    v=validate(q)
    control[label]={c:check_claim(q,c)[0] for c in ('EFFECT_OBSERVED','EFFECT_ABSENCE_OBSERVED','REVOCATION_ENFORCEMENT_OBSERVED','VERIFIED_CLOSURE')}
need(control['missing']['REVOCATION_ENFORCEMENT_OBSERVED']=='UNSUPPORTED_CLAIM','missing control')
need(control['absent']['REVOCATION_ENFORCEMENT_OBSERVED']=='SUPPORTED','negative control')
need(control['present']['EFFECT_OBSERVED']=='SUPPORTED' and control['present']['REVOCATION_ENFORCEMENT_OBSERVED']=='UNSUPPORTED_CLAIM','positive control')
summary={'cases':len(out),'validated_projections':len(projected),'no_projection':len(out)-len(projected),
         'decisions_supported':sum(x['claims']['RECEIVER_DECISION_OBSERVED']['verdict']=='SUPPORTED' for x in out),
         'authority_status_supported':sum(x['claims']['CURRENT_AUTHORITY_OBSERVED']['verdict']=='SUPPORTED' for x in out),
         'target_effect_positive':sum(x['claims']['EFFECT_OBSERVED']['verdict']=='SUPPORTED' for x in out),
         'target_absence_asserted':sum(x['claims']['EFFECT_ABSENCE_OBSERVED']['verdict']=='SUPPORTED' for x in out),
         'target_revocation_enforcement_supported':sum(x['claims']['REVOCATION_ENFORCEMENT_OBSERVED']['verdict']=='SUPPORTED' for x in out),
         'gateway_absence_assertions':len(scoped),
         'gateway_revocation_enforcement_assertions':sum('REVOCATION_ENFORCEMENT_OBSERVED' in x.get('gateway_bureau',{}).get('supported_claims',[]) for x in out),
         'verified_closure_supported':0,'verified_closure_bureau': 'UNSUPPORTED_CLAIM (no native claim in v0.1)',
         'manifests_verified':len(manifest),'controls':control}
print(json.dumps({'summary':summary,'rows':out,'target_projections':projected,'scoped_gateway_projections':scoped},indent=2,sort_keys=True))
