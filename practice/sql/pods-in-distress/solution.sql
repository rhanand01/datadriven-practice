select 
    nspace,
    count(*) as failing_pods
from k8s_pods
where status in ('Error','CrashLoopBackOff')
group by nspace
having count(status)  > 12;
