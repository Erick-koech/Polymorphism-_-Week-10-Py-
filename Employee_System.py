from abc import ABC, abstractmethod


class Employee(ABC):
    """Abstract base class for all employees"""
    
    def __init__(self, first_name: str, initial: str, last_name: str):
        self._first_name = first_name
        self._initial = initial
        self._last_name = last_name
    
    @property
    def first_name(self) -> str:
        return self._first_name
    
    @property
    def initial(self) -> str:
        return self._initial
    
    @property
    def last_name(self) -> str:
        return self._last_name
    
    def get_full_name(self) -> str:
        return f"{self._first_name} {self._initial}. {self._last_name}"
    
    @abstractmethod
    def calculate_pay(self) -> float:
        """Calculate monthly pay - must be implemented by subclasses"""
        pass
    
    def __str__(self) -> str:
        return f"{self.get_full_name()} - ${self.calculate_pay():.2f}"


class SalaryEmployee(Employee):
    """Employee paid a fixed monthly salary"""
    
    def __init__(self, first_name: str, initial: str, last_name: str, monthly_salary: float):
        super().__init__(first_name, initial, last_name)
        self._monthly_salary = monthly_salary
    
    @property
    def monthly_salary(self) -> float:
        return self._monthly_salary
    
    @monthly_salary.setter
    def monthly_salary(self, salary: float):
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self._monthly_salary = salary
    
    def calculate_pay(self) -> float:
        return self._monthly_salary
    
    def __str__(self) -> str:
        return f"Salary Employee: {super().__str__()}"


class HourlyEmployee(Employee):
    """Employee paid based on hours worked and hourly rate"""
    
    def __init__(self, first_name: str, initial: str, last_name: str, 
                 hourly_rate: float, hours_worked: float = 0):
        super().__init__(first_name, initial, last_name)
        self._hourly_rate = hourly_rate
        self._hours_worked = hours_worked
    
    @property
    def hourly_rate(self) -> float:
        return self._hourly_rate
    
    @hourly_rate.setter
    def hourly_rate(self, rate: float):
        if rate < 0:
            raise ValueError("Hourly rate cannot be negative")
        self._hourly_rate = rate
    
    @property
    def hours_worked(self) -> float:
        return self._hours_worked
    
    @hours_worked.setter
    def hours_worked(self, hours: float):
        if hours < 0:
            raise ValueError("Hours worked cannot be negative")
        self._hours_worked = hours
    
    def calculate_pay(self) -> float:
        return self._hourly_rate * self._hours_worked
    
    def __str__(self) -> str:
        return f"Hourly Employee: {super().__str__()} ({self._hours_worked} hours @ ${self._hourly_rate}/hr)"


def main():
    """Test the employee class hierarchy"""
    print("=" * 60)
    print("EMPLOYEE PAYROLL SYSTEM TEST")
    print("=" * 60)
    
    # Create salary employees
    emp1 = SalaryEmployee("John", "D", "Smith", 5000.00)
    emp2 = SalaryEmployee("Sarah", "M", "Johnson", 6500.00)
    
    # Create hourly employees
    emp3 = HourlyEmployee("Mike", "T", "Williams", 25.50, 160)
    emp4 = HourlyEmployee("Emily", "R", "Brown", 30.00, 140)
    
    # Store in a list to demonstrate polymorphism
    employees = [emp1, emp2, emp3, emp4]
    
    print("\nEmployee List:")
    print("-" * 60)
    for emp in employees:
        print(emp)
    
    # Calculate total payroll
    total_payroll = sum(emp.calculate_pay() for emp in employees)
    print("-" * 60)
    print(f"Total Monthly Payroll: ${total_payroll:.2f}")
    print("=" * 60)
    
    # Test modifying hours and recalculating
    print("\n\nTesting Dynamic Updates:")
    print("-" * 60)
    print(f"Before: {emp3}")
    emp3.hours_worked = 180
    print(f"After updating hours to 180: {emp3}")
    
    # Test error handling
    print("\n\nTesting Error Handling:")
    print("-" * 60)
    try:
        emp3.hours_worked = -10
    except ValueError as e:
        print(f"Caught error: {e}")
    
    # Demonstrate polymorphism with a function
    def print_employee_info(employee: Employee):
        """Accepts any Employee subclass"""
        print(f"\nEmployee: {employee.get_full_name()}")
        print(f"Monthly Pay: ${employee.calculate_pay():.2f}")
    
    print("\n\nPolymorphism Demonstration:")
    print("-" * 60)
    print_employee_info(emp1)
    print_employee_info(emp3)
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
