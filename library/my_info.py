from ansible.module_utils.basic import AnsibleModule
import platform, os
def main():
    m = AnsibleModule({}, supports_check_mode=True)
    m.exit_json(changed=False, my_info={
        "kernel": platform.release(),
        "system": platform.system(),
        "hostname": platform.node(),
        "user": os.getenv("USER","")
    })
if __name__ == "__main__": main()
