import sys
q=open('quelle.html',encoding='utf-8').read()
t=open(sys.argv[1],encoding='utf-8').read()
open('../index.html','w',encoding='utf-8').write(q.replace('/*THREE*/',t.replace('</script','<\\/script')))
