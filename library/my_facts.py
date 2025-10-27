from ansible.module_utils.basic import AnsibleModule
import shutil
def main():
    m = AnsibleModule({}, supports_check_mode=True)
    m.exit_json(changed=False, ansible_facts={
        "has_curl": shutil.which("curl") is not None,
        "lab_role": "nginx-lab"
    })
if __name__ == "__main__": main()
