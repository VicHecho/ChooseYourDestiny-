import re,sys
s=open('/home/claude/chooseyourdestiny-/shopify/book/htm26-full-clean.txt').read()
parts=re.split(r'===== PAGE (\d+) =====',s)
P={int(parts[i]):parts[i+1] for i in range(1,len(parts),2)}
a,b=int(sys.argv[1]),int(sys.argv[2])
for p in range(a,b+1):
    print('##### PAGE',p); print(re.sub(r'\n\s*\n+','\n',P.get(p,'(missing)')).strip())
