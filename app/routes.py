from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user, login_required
from .models import User, Expense, Budget
from .forms import RegistrationForm, LoginForm, ExpenseForm, BudgetForm
from . import db, login_manager
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
from sqlalchemy import func, extract

bp = Blueprint('main', __name__)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@bp.route('/')
def index():
    return redirect(url_for('main.login'))

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_pw = generate_password_hash(form.password.data)
        user = User(username=form.username.data, email=form.email.data, password=hashed_pw)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('main.login'))
    return render_template('register.html', form=form)

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for('main.dashboard'))
        else:
            flash('Login unsuccessful. Please check email and password.', 'danger')
    return render_template('login.html', form=form)

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))

@bp.route('/dashboard')
@login_required
def dashboard():
    expenses = Expense.query.filter_by(user_id=current_user.id).order_by(Expense.date.desc()).limit(5).all()
    total = db.session.query(func.sum(Expense.amount)).filter_by(user_id=current_user.id).scalar() or 0

    # Budget for current user
    budget = Budget.query.filter_by(user_id=current_user.id).order_by(Budget.end_date.desc()).first()
    budget_amount = budget.amount if budget else 0
    budget_start = budget.start_date.strftime('%b %d, %Y') if budget else None
    budget_end = budget.end_date.strftime('%b %d, %Y') if budget else None

    # Pie chart: spending by category
    categories = db.session.query(Expense.category, func.sum(Expense.amount)) \
        .filter_by(user_id=current_user.id).group_by(Expense.category).all()

    # Trend chart: spending by day (last 7 days)
    trend_data = []
    for i in range(6, -1, -1):
        day = (datetime.utcnow() - timedelta(days=i)).date()
        amt = db.session.query(func.sum(Expense.amount)).filter(
            Expense.user_id == current_user.id,
            Expense.date == day
        ).scalar() or 0
        trend_data.append((day.strftime('%b %d'), float(amt or 0)))

    # Bar chart: spending by month (last 6 months)
    bar_data = []
    today = datetime.utcnow().date()
    for i in range(5, -1, -1):
        month = (today.replace(day=1) - timedelta(days=30*i)).replace(day=1)
        amt = db.session.query(func.sum(Expense.amount)).filter(
            Expense.user_id == current_user.id,
            extract('month', Expense.date) == month.month,
            extract('year', Expense.date) == month.year
        ).scalar() or 0
        bar_data.append((month.strftime('%b %Y'), float(amt or 0)))

    return render_template(
        'dashboard.html',
        expenses=expenses,
        total=total,
        categories=categories,
        trend_data=trend_data,
        bar_data=bar_data,
        budget_amount=budget_amount,
        budget_start=budget_start,
        budget_end=budget_end
    )

@bp.route('/expenses', methods=['GET', 'POST'])
@login_required
def expenses():
    form = ExpenseForm()
    if form.validate_on_submit():
        expense = Expense(
            amount=form.amount.data,
            category=form.category.data,
            date=form.date.data,
            note=form.note.data,
            user_id=current_user.id
        )
        db.session.add(expense)
        db.session.commit()
        flash('Expense added!', 'success')
        return redirect(url_for('main.expenses'))
    elif request.method == "POST":
        flash('Please correct the errors below.', 'danger')
    expenses = Expense.query.filter_by(user_id=current_user.id).order_by(Expense.date.desc()).all()
    return render_template('expenses.html', form=form, expenses=expenses)

@bp.route('/budget', methods=['GET', 'POST'])
@login_required
def budget():
    form = BudgetForm()
    budget = Budget.query.filter_by(user_id=current_user.id).order_by(Budget.end_date.desc()).first()
    spent = percent = 0
    if budget:
        spent = db.session.query(func.sum(Expense.amount)).filter(
            Expense.user_id == current_user.id,
            Expense.date >= budget.start_date,
            Expense.date <= budget.end_date
        ).scalar() or 0
        percent = 100.0 * spent / budget.amount if budget.amount else 0
    if form.validate_on_submit():
        budget = Budget(
            amount=form.amount.data,
            period=form.period.data,
            start_date=form.start_date.data,
            end_date=form.end_date.data,
            user_id=current_user.id
        )
        db.session.add(budget)
        db.session.commit()
        flash('Budget set!', 'success')
        return redirect(url_for('main.budget'))
    return render_template('budget.html', form=form, budget=budget, spent=spent, percent=percent)

@bp.route('/budget/delete', methods=['POST'])
@login_required
def delete_budget():
    budget = Budget.query.filter_by(user_id=current_user.id).order_by(Budget.end_date.desc()).first()
    if budget:
        db.session.delete(budget)
        db.session.commit()
        flash('Budget deleted successfully!', 'success')
    else:
        flash('No budget found to delete.', 'warning')
    return redirect(url_for('main.budget'))