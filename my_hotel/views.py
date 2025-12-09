from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # Это автоматически запишет user_id в сессию
            messages.success(request, f'Добро пожаловать, {user.get_full_name() or user.username}!')
            return redirect('service')  # Перенаправляем на service (или home, если есть)
        else:
            messages.error(request, 'Неверный логин или пароль.')

    return render(request, 'login.html')


def logout_view(request):
    """
    Выход из системы
    """
    request.session.flush()  # Очищаем сессию
    messages.info(request, 'Вы вышли из системы.')
    return redirect('login')


def service_view(request):
    """
    Главная страница.
    Для гостей (неавторизованных) показываем список услуг.
    Для авторизованных расширить функционал.
    """
    # Получаем все услуги
    services = Service.objects.all()

    # Проверяем, авторизован ли пользователь
    is_authenticated = 'user_id' in request.session

    context = {
        'services': services,
        'is_authenticated': is_authenticated,
        'user_role': request.session.get('role', 'Гость'),
    }

    return render(request, 'service.html', context)