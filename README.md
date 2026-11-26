# Containerisation and Cloud Deployment

CSS61501 Cloud Computing, University of Gibraltar. Lab set for 29 October 2026.

A small Flask web app, packaged with Docker, tested on my computer and then deployed to AWS Elastic Beanstalk.

The application code (`app.py`) is the starter code provided by the module. I wrote the `Dockerfile` and did the build, test and deployment.

## What I did

1. Wrote a `Dockerfile`: `python:3.9-slim` base image, working directory `/app`, Flask installed with `pip`, port 80 exposed.
2. Built the image and ran it locally on port 8080.
3. Deployed it to AWS Elastic Beanstalk (Docker platform on Amazon Linux 2023).
4. Checked the environment health and the public URL, then terminated the environment to avoid costs.

## Run it

```
docker build -t cloud-assignment .
docker run -d -p 8080:80 --name my-running-app cloud-assignment
```

Then open http://localhost:8080.

## Why is the hostname a random string?

The app is not running directly on my computer but inside a container, which works like a small isolated computer. That is why the hostname shows the container ID and not the name of my computer.

## Screenshots

Running locally:

![Running locally](screenshots/running-locally.png)

Running on AWS:

![Running on AWS](screenshots/running-on-aws.png)
