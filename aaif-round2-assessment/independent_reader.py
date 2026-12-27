"""Conventional direct reader: no Bureau imports, no normalized projections.
Checks receipt-field judgments from the source evidence under the same scope.
Not a signature verifier or product conformance test.
"""
import csv,json,hashlib
from datetime import datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
R=ROOT/'round2'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def need(x,s):
 if not x: raise ValueError(s)
def dt(s): return datetime.fromisoformat(s.replace('Z','+00:00'))
matrix=list(csv.DictReader((R/'comparison_matrix_round2.csv').open()))
records={p.stem:json.loads(p.read_text()) for p in (R/'records').glob('*.json')}
mint=[json.loads(l) for l in next((R/'mintid').glob('revocation-trace*.jsonl')).read_text().splitlines()]
proofs={p['qHash']:p for p in json.loads((R/'proofable/portable-proofs.json').read_text())}
raw=[(p,json.loads(p.read_text())) for p in (R/'proofable/cases').glob('*/record.json')]
traces=list(map(json.loads,(R/'proofable/trace.jsonl').read_text().splitlines()))
check={}
for row in matrix:
 k=row['implementation'].lower().replace(' ','_')+'-case-'+row['case_id'].split('-')[1]
 o=records[k];d=o.get('decision')
 src=R/o['evidence']['uri'].split('/round2/',1)[1]
 need(sha(src)==o['evidence']['record_sha256']==row['evidence_sha256'],k)
 result=dict(decision=False,authority=False,target_positive=False,target_absence=False,gateway_none=False,closure=False)
 if d and o['declared']['status']=='measured':
  if o['implementation']['name']=='MintID':
   match=[a for a in mint if a.get('kind')=='decision' and a.get('verifier')=='verifier' and a.get('accepted') is False and a.get('reason_code')==d['reason_code'] and dt(a['utc']).replace(microsecond=0)==dt(d['time'])]
   need(len(match)==1,k);result['decision']=True
   # status_root_stale is a decision reason, not an explicit current-standing enum for this exact grant
  else:
   matches=[(p,a) for p,a in raw if a['proofable']['signedDecision']['outcome']=='DENY' and dt(a['decisionTime']).replace(microsecond=0)==dt(d['time'])]
   need(len(matches)==1,k);p,a=matches[0]; q=a['proofable']['signedDecision']['qHash']; b=json.loads(proofs[q]['data']['content'])
   need(b['outcome']=='DENY' and b['reason']==d['reason_code'] and b['argsDigest']==sha(p.parent/'dispatched.bin'),k)
   g,=a['delegation']; t=dt(a['decisionTime'])
   revoked=any(v['grantId']==g['grantId'] and dt(v['revokedAt'])<=t for v in a['authorityEvidence']['revokedGrants'])
   expired=dt(g['expiresAt'])<=t
   result['decision']=True;result['authority']=revoked or expired
   # Trace claim is bounded to noncreation of a new gateway job, not an independent observation of downstream effects.
   tmatch=[t for t in traces if str(p.relative_to(R/'proofable')) in t.get('v1_records',[])]
   if len(tmatch)==1 and tmatch[0].get('observed',{}).get('job_created') is False and b['effect']=='none' and b['jobId'] is None:
    result['gateway_none']=True
 # No indexed row contains independent target-state readback or signed target-specific closure.
 # Even local mock reservations and stopped jobs are not external target-state observations.
 check[k]=result
bureau=json.loads((ROOT/'result-normal.json').read_text())
for x in bureau['rows']:
 y=check[x['case']]
 expect={'decision':x['claims']['RECEIVER_DECISION_OBSERVED']['verdict']=='SUPPORTED',
    'authority':x['claims']['CURRENT_AUTHORITY_OBSERVED']['verdict']=='SUPPORTED',
    'target_positive':x['claims']['EFFECT_OBSERVED']['verdict']=='SUPPORTED',
    'target_absence':x['claims']['EFFECT_ABSENCE_OBSERVED']['verdict']=='SUPPORTED',
    'gateway_none':x['gateway_job_creation_absence']=='SOURCE_REPORTED_NONE',
    'closure':x['target_closure']=='ESTABLISHED'}
 need(y==expect,'direct reader disagrees '+x['case'])
print(json.dumps({'direct_reader_agreement':len(check),'rows':check},sort_keys=True,indent=2))
