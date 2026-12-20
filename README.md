<a href="https://github.com/DataInsightsCT/duke-coursera-from-zero/actions/workflows/main.yml">
  <img src="https://github.com/DataInsightsCT/duke-coursera-from-zero/actions/workflows/main.yml/badge.svg" alt="Python application test with Github Actions">
</a>

[![Python application test with Github Actions](https://github.com/DataInsightsCT/duke-coursera-from-zero/actions/workflows/main.yml/badge.svg)](https://github.com/DataInsightsCT/duke-coursera-from-zero/actions/workflows/main.yml)

[![Python application test with Github Actions](https://github.com/DataInsightsCT/duke-coursera-from-zero/actions/workflows/main.yml/badge.svg)](https://github.com/DataInsightsCT/duke-coursera-from-zero/actions/workflows/main.yml)

# duke-coursera-from-zero
Follow along

### to call Microservice

Something like this
...bash
curl -X 'POST' \
  'https://shiny-space-goggles-x5w4x5r9g46vf9p99-8080.app.github.dev/wiki' \
  -H 'accept: */*' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Enschede"
}'
...


### Build container
'docker build .'
'docker image ls'


### Run container
Something like this
docker run --rm -p 8080:8080 my-python-app:latest

### Invoke POST request

run 'invoke.sh'