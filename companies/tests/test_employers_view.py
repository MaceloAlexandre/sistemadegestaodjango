from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from accounts.models import User
from companies.models import Enterprise, Employer

class EmployersViewTest(APITestCase):

    def setUp(self):
        self.owner = User.objects.create_user(
            username="owner",  # ✅ adicionado
            name="Dono",
            email="owner@example.com",
            password="123456",
            is_owner=True
        )

        self.enterprise = Enterprise.objects.create(
            name="Empresa XPTO",
            user=self.owner
        )

        self.employer = Employer.objects.create(
            user=User.objects.create_user(
                name="Funcionário",
                email="funcionario@example.com",
                password="123456"
            ),
            enterprise=self.enterprise
        )

        self.client = APIClient()
        self.client.force_authenticate(user=self.owner)

    def test_get_employers(self):
        url = reverse('employers-list') 
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('employers', response.data)
        self.assertEqual(len(response.data['employers']), 1)
        self.assertEqual(response.data['employers'][0]['user']['name'], 'Funcionário')

    def test_post_employer_success(self):
        """Testa criação de um novo funcionário"""
        url = reverse('employers-list')
        data = {
            "name": "Novo Func",
            "email": "novo@example.com",
            "password": "123456"
        }

        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(response.data['success'])

    def test_post_employer_existing_email(self):
        """Testa erro ao tentar cadastrar um email já existente"""
        url = reverse('employers-list')
        data = {
            "name": "Outro",
            "email": "funcionario@example.com",  
            "password": "123456"
        }

        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)