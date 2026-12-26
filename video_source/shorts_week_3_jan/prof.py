import sys,time,cProfile,pstats,io
src=open('v_energy.py').read().replace("main(overlay","F_=main_(overlay") if 0 else open('v_energy.py').read()
import kit
sys.argv=['v_energy.py','energy','full','/dev/null','20']
