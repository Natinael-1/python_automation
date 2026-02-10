from fabric import Connection

key = "/home/natinael/.ssh/id_rsa" 

# servers I want to work on
servers = ["52.91.210.233", "54.237.133.112"]
username = "ubuntu"

# This function does the automation
def server_setup(conn):
    print(f"===== Connecting to {conn.host} ===")
    
    # Installs MYSQL
    print("====Installing MySQL===")
    conn.sudo('apt-get update -y', hide=True)
    # hide=True, this hides that long message when downloading libraries in my screen
    conn.sudo('apt-get install -y mysql-server')

    # Task 2: Creating Database
    print("====Creating Database===")
    db_name = "momo_dashboard"
    conn.sudo(f"mysql -e 'CREATE DATABASE {db_name};'")

    # Task 3: Upload and Run Dump
    print("[3/3] Uploading and Running SQL Dump...")
    local_file= "/home/natinael/Momo-dashboard-team3/database_setup.sql" 
    remote_file = f"/home/{username}/database_setup.sql"
    
    # Uploading the file
    conn.put(local_file, remote=remote_file)
    
    # Import it into MySQL
    conn.sudo(f"mysql {db_name} < {remote_file}")
    
    print(f"===Finished for {conn.host} ====")

# looping through servers to run the script in eachone
def main():
    for ip in servers:
        try:
            conn = Connection(
                host=ip, 
                user=username, 
                connect_kwargs={"key_filename": key}
            )
            server_setup(conn)
            
        except Exception as e:
            print(f"Failed to connect to {ip}")
            print(f"Error: {e}\n")

if __name__ == "__main__":
    main()