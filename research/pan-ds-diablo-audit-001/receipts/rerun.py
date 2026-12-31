import sys,runpy
d='/home/claude/rerun/PAN-DS-REF-IVP-001'; sys.path.append(d)
script=sys.argv[1]; sys.argv=[d+'/'+script]+sys.argv[2:]
runpy.run_path(sys.argv[0],run_name='__main__')
