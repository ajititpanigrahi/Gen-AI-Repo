# Start from a small Python image (to prepare docker image we require Docker image file)
#To run FAST API , Python software required
FROM python:3.10

# Work inside this folder in the container
#In Docker create app folder
WORKDIR /app

# Install libraries first, so Docker can reuse this step
#copy our current code to app folder of docker
COPY . /app

#install requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

#Expose FAST API port no 8000
EXPOSE 8000

# Run the program
# Run the server , allow the all 0.0.0.0 port ips
CMD ["uvicorn", "main:app","--host","0.0.0.0","--port","8000"]