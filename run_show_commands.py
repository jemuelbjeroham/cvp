from cvprac.cvp_client import CvpClient

# CVP connection details
CVP_SERVERS = ["<cvp-ip-or-hostname>"]
USERNAME = "your-username"
PASSWORD = "your-password"

# List of devices and the command to run
DEVICES = ["leaf1", "leaf2", "spine1"]   # Hostnames of devices in CVP inventory
COMMAND = "show version"

def run_show_command():
    client = CvpClient()
    client.connect(CVP_SERVERS, USERNAME, PASSWORD)

    for device in DEVICES:
        try:
            # Run command on device through CVP
            response = client.api.execute_device_cmds(
                device=device,
                cmds=[COMMAND],
                timeout=30
            )
            print(f"\n=== Output from {device} ===")
            print(response[0]['response']['output'])
        except Exception as e:
            print(f"Error running command on {device}: {e}")

if __name__ == "__main__":
    run_show_command()
