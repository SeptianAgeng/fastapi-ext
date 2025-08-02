## Docker Deploye

### Build 


''' bash
docker build -t <username>/<appname>.
'''

### RUN
''' bash
docker run -p 8000:8000 --name <appname> <username>/<appname>
'''