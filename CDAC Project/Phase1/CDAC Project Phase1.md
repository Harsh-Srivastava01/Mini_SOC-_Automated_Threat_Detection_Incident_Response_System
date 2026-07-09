# CDAC Project Phase 1





### Ubuntu Server 26.04



&#x09;	from NAT to Bridged Adapter

&#x09;User Name :- ubuntu-server

&#x09;Password :- us@123

&#x09;IP :- 172.17.3.165/22



### Kali Linux 2026.1



&#x09;	from NAT to Bridged Adapter

&#x09;User Name :- kali-linux

&#x09;Password :- kl@123

&#x09;IP :- 172.17.3.104/22



### Ubuntu VM terminal to install the official Docker



&#x09;# Update the system repository index

&#x09;	sudo apt update

&#x09;# Install dependencies and Docker components natively

&#x09;	sudo apt install openssh-server git curl docker.io docker-compose -y

&#x09;# Enable the SSH server so it boots up automatically

&#x09;	sudo systemctl enable ssh --now

&#x09;# Add your current logged-in user to the 'systemd-journal' and 'docker' system groups

&#x09;	sudo usermod -aG systemd-journal,docker $USER

&#x09;# Reload the terminal session immediately to apply the new groups without logging out

&#x09;	newgrp systemd-journal



### GitHub Create a Personal Access Token(Done by Everyone)



&#x09;# Log into GitHub.com on your laptop's web browser.

&#x09;# Click your profile picture in the top-right corner and go to Settings.

&#x09;# Scroll all the way down on the left sidebar and click Developer Settings.

&#x09;# Click Personal access tokens ➔ Tokens (classic).

&#x09;# Click Generate new token (classic).

&#x09;# Set the parameters exactly like this:

&#x09;	# Note: ubuntu-vm-token

&#x09;	# Expiration: Change it to No expiration for your project timeline.



### GitHub Personal access tokens (classic)



&#x09;ghp\_q7aDe87AKTggYCyVeB7oaGxdeOP6qk1UZxOa



### GitHub Repo



&#x09;https://github.com/Harsh-Srivastava01/Mini-SOC.git



### Clone the Project Into Your Ubuntu VM (Done by Everyone)



&#x09;# cd \~

&#x09;# git clone https://Harsh-Srivastava01:ghp\_q7aDe87AKTggYCyVeB7oaGxdeOP6qk1UZxOa@github.com/Harsh-Srivastava01/Mini-Soc.git

&#x09;# cd Mini-Soc

&#x09;# git checkout -b phase1-development



### Initializing the DevOps Infrastructure



&#x09;#Create the package manifest (requirements.txt):

&#x09;	nano requirements.txt

&#x09;#Create the application builder container file (Dockerfile):

&#x09;	nano Dockerfile

&#x09;#Create the Nginx gateway configuration (nginx.conf):

&#x09;	nano nginx.conf

&#x09;#Create the multi-container coordinator (docker-compose.yml):

&#x09;	nano docker-compose.yml

&#x09;#Launch the environment:

&#x09;	sudo docker-compose up --build -d

&#x09;#Verify the services are live:

&#x09;	sudo docker ps



### Engineering the Threat Detection Engine



&#x09;#Create the Database Interface File (database.py)

&#x09;	nano database.py

&#x09;#Create the Modern Firewall Integration Hook (firewall.py)

&#x09;	nano firewall.py

&#x09;#Create the Core Security Ingestion Parser (detector.py)

&#x09;	nano detector.py



### Running the Local Verification Test



&#x09;#Install database driver handles natively on the host OS layer:

&#x09;	sudo apt update

&#x09;	sudo apt install python3-mysql.connector -y

&#x09;#Execute your threat capture daemon application:

&#x09;	sudo python3 detector.py

&#x09;#Simulate a network credential attack against yourself:

&#x09;	hydra -l securitytest -P /usr/share/wordlists/fasttrack.txt ssh://127.0.0.1 -t 4

