import os 

def create_file(path, content=""):
    with open(path, "w") as file:
        file.write(content)


project_name = input("Enter Project name: ")
roles = input("Enter role names separted by comma: ").split(",")
playbooks = input("Enter Playbook names separted by comma: ").split(",")

os.makedirs(project_name, exist_ok=True)

folders = [
    "inventory/group_vars",
    "inventory/host_vars",
    "playbooks",
    "roles"
]

for folder in folders:
    os.makedirs(f"{project_name}/{folder}", exist_ok=True)

create_file(f"{project_name}/inventory/hosts.ini", "[webservers]\nweb01 ansible_host=web01.example.com\n")
create_file(f"{project_name}/README.md", f"# {project_name}\n\nAnsible projcet generated automatically.\n")
create_file(f"{project_name}/.gitignore", "*.log\n*.retry\n__pycache__/\n")


for role in roles:
    role = role.strip()
    os.makedirs(f"{project_name}/roles/{role}/tasks", exist_ok=True)
    create_file(
        f"{project_name}/roles/{role}/tasks/main.yml",
        "---\n- name: Add task here\n ansible.builtin.debug:\n  msg: \"Role executed successfully\"\n"
    )

for playbook in playbooks:
    playbook = playbook.strip()
    if not playbook.endswith(".yml"):
        playbook += ".yml"


    create_file(
            f"{project_name}/playbooks/{playbook}",
            "---\n- name: Sample playbook\n hosts: all\n become: true\n  roles:\n"
            + "".join([f"    -{role.strip()}\n" for role in roles ])
    )

print(f"Ansible Project '{project_name}' created successfully.")
