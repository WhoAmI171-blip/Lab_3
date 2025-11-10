DOCUMENTATION = r'''
module: my_info
short_description: Return basic host info
version_added: "1.0"
description: Returns kernel, system, hostname, user, python_version, cwd.
options:
  include_env:
    type: bool
    default: false
    description: Include PATH variable in the output
author: you
'''
EXAMPLES = r'''
- my_info:
- my_info: { include_env: true }
'''
RETURN = r'''
my_info:
  description: collected info
  returned: always
  type: dict
'''

from ansible.module_utils.basic import AnsibleModule
import platform, os
import time

def main():
    m = AnsibleModule(dict(include_env=dict(type='bool', default=False)), supports_check_mode=True)
    info = {
        "kernel": platform.release(),
        "system": platform.system(),
        "hostname": platform.node(),
        "user": os.getenv("USER",""),
        "python_version": platform.python_version(),
        "cwd": os.getcwd(),
        "timezone": (time.tzname[0] if time.tzname else "")
    }
    if m.params["include_env"]:
        info["env"] = {"PATH": os.getenv("PATH","")}
    m.exit_json(changed=False, my_info=info)

if __name__ == "__main__":
    main()
