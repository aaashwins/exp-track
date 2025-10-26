from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Expense
from .forms import ExpenseForm
from django.db.models import Sum
from django.db.models.functions import TruncDay
from datetime import date
import json
from collections import OrderedDict
from django.db.models.functions import TruncMonth
from django.contrib import messages

@login_required(login_url='/accounts/login/')
def dashboard(request):
    expenses = Expense.objects.filter(user=request.user).order_by('-date')
    last_five_expenses = expenses[:5]
    total = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    month_expenses = expenses.filter(date__month=date.today().month)
    month_total = month_expenses.aggregate(Sum('amount'))['amount__sum'] or 0

    # Category-wise summary for pie chart
    category_data = (
        month_expenses.values('category')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )
    categories = [x['category'] for x in category_data]
    category_totals = [float(x['total']) for x in category_data]

    # Daily expenses for line chart
    daily_data = (
        month_expenses.annotate(day=TruncDay('date'))
        .values('day')
        .annotate(total=Sum('amount'))
        .order_by('day')
    )
    daily_labels = [d['day'].strftime('%d %b') for d in daily_data]
    daily_totals = [float(d['total']) for d in daily_data]

    context = {
        'expenses': last_five_expenses,
        'total': total,
        'month_total': month_total,
        # JSON encode the lists for JS
        'categories_json': json.dumps(categories),
        'category_totals_json': json.dumps(category_totals),
        'daily_labels_json': json.dumps(daily_labels),
        'daily_totals_json': json.dumps(daily_totals),
    }  

    return render(request, 'expenses/dashboard.html',context)

@login_required(login_url='/accounts/login/')
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('dashboard')
    else:
        form = ExpenseForm()
    return render(request, 'expenses/add_expense.html', {'form': form})

@login_required
def edit_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'expenses/edit_expense.html', {'form': form})

@login_required
def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        expense.delete()
        next_url = request.POST.get('next', 'expense_profile')  # fallback if not provided
        messages.success(request, "Expense deleted successfully.")
        return redirect(next_url)


@login_required(login_url='/accounts/login/')
def expense_profile(request):
    # Get all user expenses
    expenses = Expense.objects.filter(user=request.user).order_by('-date')

    # Group expenses by month
    monthly_data = (
        expenses
        .annotate(month=TruncMonth('date'))
        .values('month')
        .order_by('-month')
    )

    month_expenses = OrderedDict()
    for m in monthly_data:
        month_start = m['month']
        month_entries = expenses.filter(date__month=month_start.month, date__year=month_start.year)
        month_total = month_entries.aggregate(Sum('amount'))['amount__sum'] or 0
        month_expenses[month_start.strftime('%B %Y')] = {
            'entries': month_entries,
            'total': month_total
        }

    context = {
        'month_expenses': month_expenses
    }

    return render(request, 'expenses/expense_profile.html', context)