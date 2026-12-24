"""Signs web_update.json with the same private key that signed 0.1.3.   python sign_web.py private_key.pem
Needs openssl (it comes with Git for Windows). The key stays on your PC."""
import base64, hashlib, json, subprocess, sys

u = json.load(open("web_update.json", encoding="utf-8"))
assert hashlib.sha256(open(u["file"], "rb").read()).hexdigest() == u["sha256"], "the web file was changed"
msg = "|".join(("zorva-web", u["version"], u["minApk"], u["sha256"])).encode()
sig = subprocess.run(["openssl", "dgst", "-sha256", "-sign", sys.argv[1]], input=msg, stdout=subprocess.PIPE, check=True).stdout
u["sig"] = base64.b64encode(sig).decode()
json.dump(u, open("web_update.json", "w", encoding="utf-8"), indent=2)
print("signed", u["version"])
