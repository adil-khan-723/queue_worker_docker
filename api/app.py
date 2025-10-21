from flask import Flask, request, jsonify
import tasks  # just import tasks so Celery registers them

from celery_app import celery

app = Flask(__name__)

@app.route("/task", methods=["POST"])
def create_task():
    data = request.get_json() or {}
    duration = int(data.get("duration", 5))
    task = tasks.long_task.delay(duration)
    return {"task_id": task.id}, 202

@app.route("/task/<task_id>", methods=["GET"])
def get_task_status(task_id):
    task = celery.AsyncResult(task_id)
    if task.state == "PENDING":
        return {"state": task.state, "status": "Waiting in queue"}
    elif task.state == "SUCCESS":
        return {"state": task.state, "result": task.result}
    else:
        return {"state": task.state, "status": str(task.info)}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5009)