from locust import HttpUser, task, between
import random

class ApiUser(HttpUser):
    wait_time = between(1, 3)
    @task(5)
    def get_user(self):
        uid = random.randint(1,20)
        with self.client.get(f"/users/{uid}", name=f"/users/[id]",catch_response=True) as resp:
            if resp.status_code == 404:
                resp.success()
            elif resp.status_code != 200:
                resp.failure(f"code={resp.status_code}")
    @task(2)
    def register_user(self):
        n = random.randint(10**6,10**7)
        self.client.post(f"/register", json={"name":f"u{n}","age":20,"password":"123456"})
    def on_start(self):
        pass
