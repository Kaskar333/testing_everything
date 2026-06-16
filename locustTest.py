from locust import constant
from locust import HttpUser, task, between

class AuthenticatedUser(HttpUser):
    host = "https://reqres.in"
    wait_time = constant(0)
    reqHeaders = {"x-api-key" : "reqres_85c4051a8d0449c49c032cfd99721b74", "Content-Type" : "application/json"}
    credentials = {"email": "eve.holt@reqres.in", "password": "pistol"}
    

    def on_start(self):
        self.token = None
        self.headers = {}
        self.login()

    def login(self):
        login_payload = self.credentials

        with self.client.post(
            "/api/login",
            json=login_payload,
            headers=self.reqHeaders,
            catch_response=True
        ) as response:

            if response.status_code == 200:
                self.token = response.json().get("token")
                response.success()
            else:
                response.failure(
                    f"Login failed with status code: {response.status_code}"
                )

    @task
    def access_dashboard(self):
        self.client.get(
            "/api/users",
            headers=self.reqHeaders,
        )