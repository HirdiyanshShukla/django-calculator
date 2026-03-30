from django.test import TestCase
from django.urls import reverse

class CalculatorTests(TestCase):
    
    def test_calculator_page_loads(self):
        # Setup route to view directly
        response = self.client.get(reverse('calculator'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'myapp/calculator.html')

    def test_addition(self):
        response = self.client.post(reverse('calculator'), {
            'num1': '5',
            'num2': '3',
            'operation': 'add'
        })
        self.assertEqual(response.context['result'], 8)
        self.assertContains(response, '<div class="result-value">8</div>')

    def test_subtraction(self):
        response = self.client.post(reverse('calculator'), {
            'num1': '10',
            'num2': '4.5',
            'operation': 'subtract'
        })
        self.assertEqual(response.context['result'], 5.5)
        self.assertContains(response, '<div class="result-value">5.5</div>')

    def test_multiplication(self):
        response = self.client.post(reverse('calculator'), {
            'num1': '6',
            'num2': '7',
            'operation': 'multiply'
        })
        self.assertEqual(response.context['result'], 42)
        self.assertContains(response, '<div class="result-value">42</div>')

    def test_division(self):
        response = self.client.post(reverse('calculator'), {
            'num1': '15',
            'num2': '2',
            'operation': 'divide'
        })
        self.assertEqual(response.context['result'], 7.5)
        self.assertContains(response, '<div class="result-value">7.5</div>')

    def test_divide_by_zero(self):
        response = self.client.post(reverse('calculator'), {
            'num1': '10',
            'num2': '0',
            'operation': 'divide'
        })
        self.assertEqual(response.context['error'], 'Cannot divide by zero')
        self.assertContains(response, 'Cannot divide by zero')

    def test_invalid_operation(self):
        response = self.client.post(reverse('calculator'), {
            'num1': '10',
            'num2': '5',
            'operation': 'unknown_op'
        })
        self.assertEqual(response.context['error'], 'Invalid operation selected')
        self.assertContains(response, 'Invalid operation selected')

    def test_invalid_inputs(self):
        response = self.client.post(reverse('calculator'), {
            'num1': 'xyz',
            'num2': '5',
            'operation': 'add'
        })
        self.assertEqual(response.context['error'], 'Please enter valid numbers')
        self.assertContains(response, 'Please enter valid numbers')
