# Render completo de un formato en 3 procesos paralelos y codificación.  python todo.py h 3
import subprocess, sys
fmt, sub = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "3"
N = 900; cuts = [0, 300, 600, 900]
ps = [subprocess.Popen([sys.executable, "render.py", "frames", fmt, str(cuts[i]), str(cuts[i + 1]), sub]) for i in range(3)]
assert all(p.wait() == 0 for p in ps)
subprocess.run([sys.executable, "render.py", "encode", fmt], check=True)
