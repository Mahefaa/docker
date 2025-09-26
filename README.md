A repo I used to learn Docker with Mister Tristan WINSTANTLEY.
We have learnt about Dockerfile, networks, difference between VM and container, docker compose. I'll add docker secrets and env variables later
env spec:

```txt
POSTGRES_DB="mydb"
POSTGRES_USER="myuser"
POSTGRES_PASSWORD="mypassword"
```
Build and run:
```bash
./run.sh your_env_file
```
Open `http://localhost:8086` in your browser.
