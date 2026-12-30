from rest_framework_simplejwt.tokens import RefreshToken

from menu.models import MenuItem

from .base import AuthenticatedAPITestCase


class MenuItemTest(AuthenticatedAPITestCase):
    def setUp(self):
        self.user = self.create_user(username="test", email="test@example.com")
        self.admin = self.create_user(username="admin", email="admin@example.com", role="admin")
        self.authenticate(self.user)

        self.admin_token = str(RefreshToken.for_user(self.admin).access_token)

        self.menu_item_name = "menu_item_test"
        self.menu_item = MenuItem.objects.create(
            name=self.menu_item_name,
            price=100,
            image_upload_url="",
            available=True,
            updated_by=self.user,
        )

        self.payload_test_menu_item = {
            "name": "test_menu_item",
            "price": 100,
            "image_upload_url": "",
        }

    def tearDown(self):
        MenuItem.objects.filter(name="menu_item_test").delete()

    def test_get_all_menu_items_without_perm(self):
        self.clear_authentication()
        response = self.client.get("/api/menu")
        self.assertEqual(response.status_code, 200)

    def test_page_size_query_param_returns_whole_menu(self):
        for index in range(20):
            MenuItem.objects.create(name=f"extra_{index}", price=1)
        response = self.client.get("/api/menu?page_size=100")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"]), 21)
        MenuItem.objects.filter(name__startswith="extra_").delete()

    def test_get_all_menu_items(self):
        response = self.client.get("/api/menu")
        self.assertEqual(response.status_code, 200)
        data = response.data
        self.assertEqual(data["count"], 1)

    def test_get_a_menu_item_without_perm(self):
        self.clear_authentication()
        response = self.client.get(f"/api/menu/{self.menu_item.id}")
        self.assertEqual(response.status_code, 200)

    def test_get_a_menu_item(self):
        response = self.client.get(f"/api/menu/{self.menu_item.id}")
        self.assertEqual(response.status_code, 200)
        data = response.data
        self.assertEqual(len(data), 1)
        menu_item = data.get("menu_item")
        self.assertEqual(menu_item.get("name"), self.menu_item_name)

    def test_get_undefined_menu_item(self):
        undefined_id = -1
        response = self.client.get(f"/api/menu/{undefined_id}")
        self.assertEqual(response.status_code, 404)

    def test_create_new_menu_item_without_admin_perm(self):
        response = self.client.post("/api/menu", data=self.payload_test_menu_item)
        self.assertEqual(response.status_code, 403)

    def test_create_new_menu_item_with_admin_perm(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.admin_token}")

        response = self.client.post("/api/menu", data=self.payload_test_menu_item)

        self.assertEqual(response.status_code, 201)


class SeedMenuTest(AuthenticatedAPITestCase):
    def test_seed_runs_once(self):
        from django.core.management import call_command

        call_command("seed_menu")
        count = MenuItem.objects.count()
        self.assertGreaterEqual(count, 40)
        call_command("seed_menu")
        self.assertEqual(MenuItem.objects.count(), count)

    def test_seed_items_all_have_images(self):
        from django.core.management import call_command

        call_command("seed_menu")
        self.assertFalse(MenuItem.objects.filter(image_upload_url="").exists())

    def test_seed_creates_single_demo_user_who_can_login(self):
        from django.core.management import call_command

        from authen.models import User

        call_command("seed_menu")
        call_command("seed_menu")
        self.assertEqual(User.objects.filter(email="demo@gmail.com").count(), 1)
        response = self.client.post("/api/users/login", {"email": "demo@gmail.com", "password": "password"})
        self.assertEqual(response.status_code, 200)
