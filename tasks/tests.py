from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class AuthTests(APITestCase):
    def test_user_can_register_and_login(self):
        register_url = reverse("register")
        payload = {"username": "alice", "password": "strongpass123"}
        response = self.client.post(register_url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        login_url = reverse("login")
        response = self.client.post(
            login_url,
            {"username": "alice", "password": "strongpass123"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)


class TaskTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="bob", password="password123")
        login_url = reverse("login")
        response = self.client.post(
            login_url,
            {"username": "bob", "password": "password123"},
            format="json",
        )
        self.access_token = response.data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.access_token}")

    def test_authenticated_user_can_crud_tasks(self):
        list_url = reverse("task-list")

        create_payload = {"title": "Test Task", "description": "Details"}
        create_response = self.client.post(list_url, create_payload, format="json")
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        task_id = create_response.data["id"]

        list_response = self.client.get(list_url)
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_response.data), 1)

        detail_url = reverse("task-detail", args=[task_id])
        detail_response = self.client.get(detail_url)
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)
        self.assertEqual(detail_response.data["title"], "Test Task")

        update_payload = {"title": "Updated", "description": "Updated", "completed": True}
        update_response = self.client.put(detail_url, update_payload, format="json")
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertTrue(update_response.data["completed"])

        delete_response = self.client.delete(detail_url)
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)

    def test_unauthenticated_user_cannot_create_tasks(self):
        self.client.credentials()
        list_url = reverse("task-list")
        response = self.client.post(
            list_url, {"title": "Anon task", "description": ""}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

