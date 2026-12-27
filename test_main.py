import os, struct, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__))
def test_gate():
    p=os.path.join(HERE,"entry.png"); size=os.path.getsize(p)
    assert 0<size<=1048576, size
    with open(p,"rb") as f: data=f.read(24)
    assert data[:8]==b"\x89PNG\r\n\x1a\n"
    w,h=struct.unpack(">II",data[16:24]); assert (w,h)==(1024,1024),(w,h)
def test_main_runs(tmp_path=None):
    r=subprocess.run([sys.executable,os.path.join(HERE,"main.py")],capture_output=True,text=True,cwd=HERE)
    assert r.returncode==0, r.stderr
if __name__=="__main__":
    test_gate(); test_main_runs(); print("ok")
