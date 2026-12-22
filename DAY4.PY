{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": []
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "source": [
        "# Q1. E-Commerce Shopping Application:\n",
        "An online shopping company wants to develop a billing system that automatically calculates discounts based on the customer's purchase amount. Problem statement: A customer visits an online shopping website and adds multiple products to the shopping cart. The application should collect the customer's details and calculate the final payable amount. The company has introduced the following discount rules:\n",
        "\n",
        "Purchase amount = Discount\n",
        "1.Below ₹1,000 = No discount\n",
        "\n",
        "2.₹1,000–₹4,999 = 5%\n",
        "\n",
        "3.₹5,000–₹9,999 = 10%\n",
        "\n",
        "4.₹10,000 and above = 20%\n",
        "\n",
        "Additional rules:\n",
        "1.If the customer is a premium member, provide an additional 5% discount.\n",
        "\n",
        "2.If the total purchase amount is above ₹5,000, delivery is free.\n",
        "\n",
        "3.Otherwise, charge ₹50 for delivery.\n",
        "\n",
        "Student requirements:\n",
        "1.Accept customer name.\n",
        "\n",
        "2.Accept product price and quantity.\n",
        "\n",
        "3.Calculate total purchase amount.\n",
        "\n",
        "4.Check the discount eligibility.\n",
        "\n",
        "5.Check whether the customer is a premium member.\n",
        "\n",
        "6.Calculate the discount and delivery charge.\n",
        "\n",
        "7.Display the final bill."
      ],
      "metadata": {
        "id": "C07EC_Cjarym"
      }
    },
    {
      "cell_type": "code",
      "execution_count": 1,
      "metadata": {
        "id": "CAhLQlrqaazW",
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "outputId": "50cb7226-1f35-4a8a-d07d-06e21dd8f899"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "enter the name :rishi\n",
            "enter the pro_price300\n",
            "enter the pro_quantity2\n",
            "enter yes or no:yes\n",
            "Customer_name : rishi\n",
            "Pro_price: 300\n",
            "Pro_quantity : 2\n",
            "Premium_member : yes\n",
            "Purchase_amount : 600\n",
            "discount : 0\n",
            "discount_amount : 0.0\n",
            "delivery : 50\n",
            "Total : 650.0\n"
          ]
        }
      ],
      "source": [
        "Customer_name = input(\"enter the name :\")\n",
        "Pro_price = int(input(\"enter the pro_price\"))\n",
        "Pro_quantity = int(input(\"enter the pro_quantity\"))\n",
        "Purchase_amount = Pro_price*Pro_quantity\n",
        "Premium_member = input(\"enter yes or no:\")\n",
        "\n",
        "if Purchase_amount<1000:\n",
        "  discount = 0\n",
        "elif Purchase_amount>1000 and Purchase_amount<4999:\n",
        "  discount = 5\n",
        "elif Purchase_amount>5000 and Purchase_amount<9999:\n",
        "  discount = 10\n",
        "else:\n",
        "  discount = 20\n",
        "\n",
        "  if Premium_member == 'yes':\n",
        "    discount += 5\n",
        "\n",
        "discount_amount = Purchase_amount*discount/100\n",
        "\n",
        "\n",
        "if Purchase_amount >5000:\n",
        "  delivery = 0\n",
        "else:\n",
        "  delivery = 50\n",
        "\n",
        "Total = Purchase_amount-discount_amount+delivery\n",
        "print(\"Customer_name :\",Customer_name)\n",
        "print(\"Pro_price:\",Pro_price)\n",
        "print(\"Pro_quantity :\",Pro_quantity)\n",
        "print(\"Premium_member :\",Premium_member)\n",
        "print(\"Purchase_amount :\",Purchase_amount)\n",
        "print(\"discount :\",discount)\n",
        "print(\"discount_amount :\",discount_amount)\n",
        "print(\"delivery :\",delivery)\n",
        "print(\"Total :\",Total)"
      ]
    },
    {
      "cell_type": "markdown",
      "source": [
        "Q2. Banking Application:\n",
        "A bank wants to develop a simple ATM withdrawal system that checks customer balance and withdrawal eligibility. Problem statement: A customer visits an ATM and requests a cash withdrawal. The system must validate the transaction before dispensing money.\n",
        "\n",
        "Business rules:\n",
        "1.Minimum account balance must be ₹500 after withdrawal.\n",
        "\n",
        "2.Minimum withdrawal amount is ₹100. Withdrawal amount must be a multiple of ₹100.\n",
        "\n",
        "3.Maximum single withdrawal is ₹20,000.\n",
        "\n",
        "4.If the withdrawal is valid, deduct the amount from the account balance.\n",
        "\n",
        "5.If the balance is insufficient, display an appropriate message.\n",
        "\n",
        "Student requirements:\n",
        "1.Accept customer name.\n",
        "\n",
        "2.Accept account balance.\n",
        "\n",
        "3.Accept withdrawal amount.\n",
        "\n",
        "4.Validate the withdrawal amount.\n",
        "\n",
        "5.Check the available balance.\n",
        "\n",
        "6.Calculate the remaining balance.\n",
        "\n",
        "7.Display transaction status.\n",
        "\n",
        "Expected output:\n",
        "Customer: Ravi Available Balance: 15000 Withdrawal Amount: 5000\n",
        "\n",
        "Transaction Successful!\n",
        "\n",
        "Withdrawn Amount: 5000 Remaining Balance: 1000"
      ],
      "metadata": {
        "id": "6FtDu0fUgoJ7"
      }
    },
    {
      "cell_type": "code",
      "source": [
        "Cus_name = input(\"enter the name:\")\n",
        "acc_bal = int(input(\"enter the bal:\"))\n",
        "with_amo = int(input(\"enter the withdrawal:\"))\n",
        "\n",
        "if acc_bal <=500:\n",
        "  print(\"Insufficient Balance\")\n",
        "if with_amo < 100:\n",
        "  print(\"Minimum withdrawal amount is ₹100\")\n",
        "if with_amo % 100 != 0:\n",
        "  print(\"Withdrawal amount must be a multiple of ₹100\")\n",
        "\n",
        "\n",
        "  if with_amo > 20000:\n",
        "    print(\"Maximum single withdrawal is ₹20,000\")\n",
        "if acc_bal > with_amo:\n",
        "  print(\"Transaction Successful\")\n",
        "  print(\"with_amo:\",with_amo)\n",
        "  print(\"Remaining Balance:\",acc_bal-with_amo)\n",
        "else:\n",
        "  print(\"Insufficient Balance\")\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "t8lKIbdegn5D",
        "outputId": "401a4ebb-000f-47ef-95ac-e143ca01b7d1"
      },
      "execution_count": 5,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "enter the name:chandu\n",
            "enter the bal:15000\n",
            "enter the withdrawal:5000\n",
            "Transaction Successful\n",
            "with_amo: 5000\n",
            "Remaining Balance: 10000\n"
          ]
        }
      ]
    },
    {
      "cell_type": "markdown",
      "source": [
        "Q3. Movie Ticket Booking System:\n",
        "Story: Online Movie Ticket Booking: A cinema company wants to automate ticket pricing based on customer age, show timing and ticket category. Problem statement: The cinema offers different ticket prices depending on the show and seating category. Pricing rules:\n",
        "\n",
        "Category = Ticket price\n",
        "Regular = ₹150\n",
        "\n",
        "Premium = ₹250\n",
        "\n",
        "Recliner = ₹400\n",
        "\n",
        "Additional rules:\n",
        "1.Children below 12 years receive a 50% discount.\n",
        "\n",
        "2.Senior citizens aged 60 and above receive a 30% discount.\n",
        "\n",
        "3.Morning shows receive a 10% discount.\n",
        "\n",
        "4.Online booking charges are ₹20 per ticket.\n",
        "\n",
        "5.Customers booking 5 or more tickets receive a ₹50 group discount on the total booking.\n",
        "\n",
        "Student requirements:\n",
        "1.Accept customer name and age.\n",
        "\n",
        "2.Accept ticket category.\n",
        "\n",
        "3.Accept number of tickets.\n",
        "\n",
        "4.Accept show type (morning/evening).\n",
        "\n",
        "5.Calculate the ticket amount.\n",
        "\n",
        "6.Apply eligible discounts.\n",
        "\n",
        "7.Add online booking charges.\n",
        "\n",
        "8.Display the final amount.\n",
        "\n"
      ],
      "metadata": {
        "id": "Ok3UvCZKheYx"
      }
    },
    {
      "cell_type": "code",
      "source": [
        "name = input(\"Enter the name: \")\n",
        "age = int(input(\"Enter the age: \"))\n",
        "category = input(\"Enter the category: \")\n",
        "ticket = int(input(\"No of tickets: \"))\n",
        "show = input(\"Enter the show Type (morning/evening): \")\n",
        "booking = input(\"Online Booking(yes/no): \")\n",
        "price = 0\n",
        "dis = 0\n",
        "\n",
        "if category == \"Regular\":\n",
        "  price = price + 150\n",
        "\n",
        "elif category == \"Premium\":\n",
        "  price = price + 250\n",
        "\n",
        "elif category == \"Recliner\":\n",
        "  price = price + 400\n",
        "\n",
        "total = price*ticket\n",
        "\n",
        "\n",
        "if show == \"Morning\":\n",
        "  dis += 10\n",
        "\n",
        "if age < 12:\n",
        "  dis += 50\n",
        "elif age >= 60:\n",
        "  dis+= 30\n",
        "\n",
        "\n",
        "\n",
        "dis_amt = total*dis/100\n",
        "\n",
        "final = total - dis_amt\n",
        "\n",
        "if booking == \"yes\":\n",
        "  final = final + 20\n",
        "\n",
        "if ticket >= 5:\n",
        "  final = final - 50\n",
        "\n",
        "print(\"Total amount: \", total)\n",
        "print(\"Discount: \", dis)\n",
        "print(\"Discount amount:\", dis_amt)\n",
        "print(\"Final amount: \", final)\n",
        "\n",
        "\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "2XctRNEphkvZ",
        "outputId": "416da25d-b6b6-43d8-fe13-dfb5f371dec0"
      },
      "execution_count": 8,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Enter the name: rishi\n",
            "Enter the age: 20\n",
            "Enter the category: Regular\n",
            "No of tickets: 2\n",
            "Enter the show Type (morning/evening): morning\n",
            "Online Booking(yes/no): yes\n",
            "Total amount:  300\n",
            "Discount:  0\n",
            "Discount amount: 0.0\n",
            "Final amount:  320.0\n"
          ]
        }
      ]
    },
    {
      "cell_type": "markdown",
      "source": [
        "Q4. Employee Payroll Management System\n",
        "Story: Company HR and Payroll System A software company wants to automate its employee salary calculation based on attendance, performance and experience.\n",
        "\n",
        "Problem statement:\n",
        "The HR department currently calculates employee salaries manually. They want a Python program to calculate monthly salary and incentives. Business rules:\n",
        "\n",
        "1.Basic salary is provided by HR. HRA = 20% of basic salary.\n",
        "\n",
        "2.Travel allowance = 10% of basic salary.\n",
        "\n",
        "3.If attendance is below 20 days, deduct ₹500 per absent day (based on 22 working days).\n",
        "\n",
        "4.If performance rating is 4 or above out of 5, provide a 10% performance bonus on basic salary.\n",
        "\n",
        "5.Employees with more than 5 years of experience receive an additional ₹2,000 incentive.\n",
        "\n",
        "6.Calculate final salary after deductions and additions.\n",
        "\n",
        "Student requirements:\n",
        "1.Accept employee name and ID.\n",
        "\n",
        "2.Accept basic salary.\n",
        "\n",
        "3.Accept attendance days.\n",
        "\n",
        "4.Accept performance rating.\n",
        "\n",
        "5.Accept years of experience.\n",
        "\n",
        "6.Calculate allowances and deductions.\n",
        "\n",
        "7.Apply eligible incentives.\n",
        "\n",
        "8.Display a detailed salary slip.\n",
        "\n",
        "Expected output:\n",
        "Employee Name: Suresh Basic Salary: 40000 Attendance: 22 Performance Rating: 5 Experience: 7 years\n",
        "\n",
        "HRA: 8000 Travel Allowance: 4000 Performance Bonus: 4000 Experience Bonus: 2000 Deduction: 0\n",
        "\n",
        "Final Salary: 580"
      ],
      "metadata": {
        "id": "wdy9iqFcjHy7"
      }
    },
    {
      "cell_type": "code",
      "source": [
        "emp_name  = input(\"Employee Name: \" )\n",
        "emp_id = int(input(\"Employee id: \"))\n",
        "salary = int(input(\"Salary: \"))\n",
        "atten = int(input(\"Attendance: \"))\n",
        "rating = int(input(\"performance Rating: \"))\n",
        "exp = int(input(\"Experience: \"))\n",
        "ded = 0\n",
        "bonus = 0\n",
        "inc = 0\n",
        "\n",
        "hra = salary*20/100\n",
        "print(\"HRA: \", hra)\n",
        "trav_all = salary*10/100\n",
        "print(\"Travel Allowance: \", trav_all)\n",
        "\n",
        "if atten < 20:\n",
        "  ded = (20 - atten)*500\n",
        "\n",
        "if rating >= 4:\n",
        "  bonus = salary*10/100\n",
        "\n",
        "if exp > 5:\n",
        "  inc = salary + 2000\n",
        "\n",
        "final = salary + bonus + inc - ded\n",
        "print(\"Final Salary: \",final)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "CfERHGlrjHjD",
        "outputId": "5a8a4809-5c10-4ef7-b64d-075b557a3a9e"
      },
      "execution_count": 9,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Employee Name: rishi\n",
            "Employee id: 2003\n",
            "Salary: 26000\n",
            "Attendance: 25\n",
            "performance Rating: 4\n",
            "Experience: 3\n",
            "HRA:  5200.0\n",
            "Travel Allowance:  2600.0\n",
            "Final Salary:  28600.0\n"
          ]
        }
      ]
    },
    {
      "cell_type": "markdown",
      "source": [
        "5. Electricity Bill Calculation System\n",
        "Story: Electricity Board Billing Application An electricity distribution company wants to calculate monthly bills according to the units consumed by households. Problem statement: The electricity board follows a slab-based billing system. For this exercise, use these sample rates:\n",
        "\n",
        "Units consumed - Rate\n",
        "First 100 units - ₹2/unit\n",
        "\n",
        "Next 100 units (101–200) - ₹3/unit\n",
        "\n",
        "Next 300 units (201–500) - ₹5/unit\n",
        "\n",
        "Above 500 units - ₹7/unit\n",
        "\n",
        "Additional rules:\n",
        "1.Fixed monthly charge = ₹50.\n",
        "\n",
        "2.If consumption exceeds 500 units, add an environmental surcharge of 5% on the energy charge.\n",
        "\n",
        "3.If the customer is a senior citizen, provide a fixed rebate of ₹50.\n",
        "\n",
        "4.Final bill should not be negative.\n",
        "\n",
        "Student requirements:\n",
        "1.Accept customer name.\n",
        "\n",
        "2.Accept previous and current meter readings.\n",
        "\n",
        "3.Calculate consumed units.\n",
        "\n",
        "4.Validate meter readings.\n",
        "\n",
        "5.Calculate the bill based on slabs.\n",
        "\n",
        "6.Apply surcharge and rebate.\n",
        "\n",
        "7.Display the final bill."
      ],
      "metadata": {
        "id": "U0P1gCQ4oAlr"
      }
    },
    {
      "cell_type": "code",
      "source": [
        "cus_name = input(\"Customer Name: \")\n",
        "c_reading  = int(input(\"Current Meter Reading: \"))\n",
        "p_reading = int(input(\"Previous Meter Reading: \"))\n",
        "senior = input(\"Senior Citizen(yes/no): \")\n",
        "units = c_reading - p_reading\n",
        "fixed = 50\n",
        "rebate = 0\n",
        "sub = 0\n",
        "\n",
        "\n",
        "\n",
        "if units <= 100:\n",
        "  price = units*2\n",
        "\n",
        "elif units <= 200:\n",
        "  price = (100 * 2) + ((units - 100) * 3)\n",
        "\n",
        "elif units <= 500:\n",
        "  price = (100 * 2) + (100 * 3) + ((units - 200) * 5)\n",
        "\n",
        "else:\n",
        "  price = (100 * 2) + (100 * 3) + (300 * 5) + ((units - 500) * 7)\n",
        "\n",
        "if senior == \"yes\":\n",
        "  rebate = 50\n",
        "\n",
        "if units > 500:\n",
        "  sub = 50\n",
        "\n",
        "total = price + fixed - rebate + sub\n",
        "print(\"Units Consumed:\", units)\n",
        "print(\"Energy Charge:\", price)\n",
        "print(\"Fixed Charge:\", fixed)\n",
        "print(\"Environmental Surcharge:\", sub)\n",
        "print(\"Senior Citizen Rebate:\", rebate)\n",
        "print(\"Final Bill Amount: Rs.\", total)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "djB9sDhgoE5L",
        "outputId": "03dc7b5a-458c-4bc0-8d78-9e308ebc0531"
      },
      "execution_count": 10,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Customer Name: rishi\n",
            "Current Meter Reading: 300\n",
            "Previous Meter Reading: 120\n",
            "Senior Citizen(yes/no): yes\n",
            "Units Consumed: 180\n",
            "Energy Charge: 440\n",
            "Fixed Charge: 50\n",
            "Environmental Surcharge: 0\n",
            "Senior Citizen Rebate: 50\n",
            "Final Bill Amount: Rs. 440\n"
          ]
        }
      ]
    }
  ]
}
