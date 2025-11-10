# my_facts module for Lab 3
from ansible.module_utils.basic import AnsibleModule
import shutil, subprocess

def _os_release():
    data={}
    try:
        with open("/etc/os-release") as f:
            for ln in f:
                if "=" in ln:
                    k,v=ln.strip().split("=",1)
                    data[k]=v.strip('"')
    except Exception:
        pass
    return {
        "os_id": data.get("ID",""),
        "os_name": data.get("NAME",""),
        "os_version_id": data.get("VERSION_ID","")
    }

def _bin_version(bin_name):
    if shutil.which(bin_name):
        try:
            out = subprocess.check_output([bin_name, "--version"], text=True, stderr=subprocess.STDOUT)
            return out.splitlines()[0]
        except Exception:
            return ""
    return ""

def main():
    m = AnsibleModule({}, supports_check_mode=True)
    facts = {
        "has_curl":  shutil.which("curl")  is not None,
        "has_nginx": shutil.which("nginx") is not None,
        "lab_role": "nginx-lab", "is_container": __import__("os").path.exists("/.dockerenv")
    }
    facts.update(_os_release())
    facts["curl_version"]  = _bin_version("curl")  if facts["has_curl"]  else ""
    facts["nginx_version"] = _bin_version("nginx") if facts["has_nginx"] else ""
    m.exit_json(changed=False, ansible_facts=facts)

if __name__ == "__main__":
    main()
