# Iris ML Docker Experiment

Files included:
- model.py          : trains a RandomForest on the iris dataset and saves iris_model.pkl
- simple_predict.py : loads iris_model.pkl and prints predictions for 3 sample rows
- iris_model.pkl    : a pre-saved model (so container can run predict immediately)
- requirements.txt  : Python dependencies
- Dockerfile        : instructions to build a Docker image that runs model.py then simple_predict.py

## How to use (locally)
1. Put all files into a single folder (they are packaged together here).
2. Open terminal and cd to that folder.
3. Build the docker image:
   docker build -t iris-ml-model .
4. Run the container:
   docker run --rm iris-ml-model

The container will run `model.py` (train and save) and then `simple_predict.py` (load and show predictions).

## Notes
- Google Colab cannot run Docker. Run the `docker build` and `docker run` commands on your local machine with Docker installed, or use services that support Docker (GitHub Codespaces, Cloud Shell, etc).
- If you want a serving API (Flask/FastAPI) instead of a script, I can provide a second Dockerfile and an app file — tell me and I'll add it.
