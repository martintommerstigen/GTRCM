import pathlib,json,shutil,os,sys
source=pathlib.Path(sys.argv[1])/'g89-generations';dest=pathlib.Path(sys.argv[2])/'g89-generations'
assert not dest.exists()
dest.mkdir(parents=True);d=json.loads((source/'CURRENT.json').read_text());e=d['history'][0]
shutil.copytree(source/e['id'],dest/e['id'],copy_function=os.link)
(dest/'CURRENT.json').write_text(json.dumps(dict(schema=1,history=[e])))
print(e)
