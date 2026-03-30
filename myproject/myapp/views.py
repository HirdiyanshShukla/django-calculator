from django.shortcuts import render

def calculator(request):
    result = None
    error = None
    
    if request.method == 'POST':
        num1_str = request.POST.get('num1')
        num2_str = request.POST.get('num2')
        operation = request.POST.get('operation')
        
        try:
            num1 = float(num1_str)
            num2 = float(num2_str)
            
            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 == 0:
                    error = "Cannot divide by zero"
                else:
                    result = num1 / num2
            else:
                error = "Invalid operation selected"
                
            if result is not None and result.is_integer():
                result = int(result)
                
        except (ValueError, TypeError):
            error = "Please enter valid numbers"
            
    return render(request, 'myapp/calculator.html', {'result': result, 'error': error})
