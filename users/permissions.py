from rest_framework import permissions


class IsActiveEmployee(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and hasattr(request.user, "employee")
            and request.user.employee.is_active_employee
        )


class IsActiveEmployeeOrReadOnly(permissions.BasePermission):
    """
    Активные сотрудники имеют полный доступ,
    остальные аутентифицированные пользователи - только чтение.
    """

    def has_permission(self, request, view):
        # Разрешаем безопасные методы всем аутентифицированным
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated

        # Для изменяющих операций требуем активного сотрудника
        return (
            request.user
            and request.user.is_authenticated
            and hasattr(request.user, "employee")
            and request.user.employee.is_active_employee
        )
