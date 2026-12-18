import argparse
p=argparse.ArgumentParser();p.add_argument('--name',required=True);p.add_argument('--url',required=True);p.add_argument('--desc',default='');p.add_argument('--pages',default='')
a=p.parse_args();lines=[f"# {a.name}","",f"> {a.desc}","",f"Website: {a.url}","","## Key pages"]
for pg in a.pages.split(';'):
 if '|' in pg:t,u=pg.split('|',1);lines.append(f"- [{t.strip()}]({u.strip()})")
open('llms.txt','w').write("\n".join(lines)+"\n");print("llms.txt written")
