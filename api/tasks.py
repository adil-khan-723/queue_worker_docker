from celery_app import celery

@celery.task(bind=True)
def long_task(self, duration):
    import time
    for i in range(duration):
        self.update_state(state="PROGRESS", meta={"step": i + 1})
        time.sleep(1)
    return {"message": f"Task completed in {duration}s"}