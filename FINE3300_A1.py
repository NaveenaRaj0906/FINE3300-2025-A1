"""
Naveena Rajcumar 220285722: FINE 3300 ASSIGNMENT #1 
PART 1: Mortgage Payment 
This program incorporates a mortgage payment class of which will embody a payment function that would take input from the user 
and calculate their mortgage payment 
note: the interest rate that it collects from the user is compounded semi-annually, therefore it is important to find the EAR and then 
use that rate to find the period rates for usage in the pmt formula  
"""
#Create the class and name it MortgagePayment
#Define MortgagePayment 
class MortgagePayment:
        def __init__(self, rate_amt, years_amt):
            #store the rate_amt in object variable for memory to be used in calculations 
            self.rate_amt= (rate_amt/100) #divide the rate amount by 100 to convert into decimal early before being used 
            #store the years_amount in object variable years_amount for memory to be used in calculations 
            self.years_amt = years_amt
        #define payment fucntion     
        def payments(self, principal_amt):
            #store the principal_amt in object variable for memory to be used in calculations 
            self.principal_amt = principal_amt 
            #converting the semi-annual compounded interest rate intially quoted into a effective annual rate 
            ear = (1+(self.rate_amt/2))**2 - 1
            #period rate for monthly payments 
            r_monthly = (1+ear)**(1/12)-1
            #period rate for semi_monthly payments 
            r_semi_monthly = (1+ear)**(1/24)-1
            #period rate for bi_weekly payments &rapid_bi_weekly
            r_bi_weekly = (1+ear)**(1/26)-1
            #period rate for weekly payments &rapid weekly 
            r_weekly = (1+ear)**(1/52)-1
            #calculate time at period n for monthly payments
            n_monthly = self.years_amt*12
            #calculate time at period n for semi-montly payments
            n_semi_monthly = self.years_amt*24
            #calculate time at period n for bi-weekly payments
            n_bi_weekly = self.years_amt*26
            #calculate time at period n for weekly payments
            n_weekly = self.years_amt*52
            #Calculate the payment for monthly 
            monthly_pmt = self.principal_amt*r_monthly/(1-(1+r_monthly)**(-n_monthly))
            #Calculate the payment for semi_monthly
            semi_monthly_pmt = self.principal_amt*r_semi_monthly/(1-(1+r_semi_monthly)**(-n_semi_monthly))
            #Calculate the payment for bi_weekly
            bi_weekly_pmt = self.principal_amt*r_bi_weekly/(1-(1+r_bi_weekly)**(-n_bi_weekly))
            #Calculate the payment for weekly
            weekly_pmt = self.principal_amt*r_weekly/(1-(1+r_weekly)**(-n_weekly))
            #Calculate the payment for rapid_bi_weekly
            rapid_bi_weekly_pmt = monthly_pmt/2
            #Calculate the payment for rapid_weekly
            rapid_weekly_pmt = monthly_pmt/4
           #return final result of class function to the main program
            return (monthly_pmt, semi_monthly_pmt,bi_weekly_pmt, weekly_pmt, rapid_bi_weekly_pmt, rapid_weekly_pmt)# rapid_bi_weekly, weekly, rapid_weekly)
        
#ask the user to input the principal amount 
principal_amt = float(input("Enter the mortgage principal amount ($): "))
#ask the user to input the semi-annual compounded rate they were quoted 
rate_amt = float(input("Enter the quoted interest rate (%): "))
#ask the user for the amount of years the mortgage will be ammoratized for 
years_amt = float(input("Enter the amount of years the payment will be ammoratized for: "))
#creagte mortgage object out of MortgagePayment class
mortgage = MortgagePayment (rate_amt, years_amt)
#calling on the funtion 
monthly_pmt, semi_monthly_pmt,bi_weekly_pmt, weekly_pmt,rapid_bi_weekly_pmt,rapid_weekly_pmt = mortgage.payments(principal_amt)
#turn the montly payment into a string rounded to the nearest penny and then print
print("Monthly Payment: " + str(round(monthly_pmt,2)))
#turn the semi-montly payment into a string rounded to the nearest penny and then print 
print("Semi-Monthly Payment: " + str(round(semi_monthly_pmt,2))) 
#turn the bi-weekly payment into a string rounded to the nearest penny and then print
print("Bi-Weekly Payment: " + str(round(bi_weekly_pmt,2))) 
#turn the rapid bi-weekly payment into a string rounded to the nearest penny and then print  
print("Rapid Bi-Weekly Payment: " + str(round(rapid_bi_weekly_pmt,2))) 
#turn the weekly payment into a string rounded to the nearest penny and then print  
print("Weekly Payment: " + str(round(weekly_pmt,2))) 
#turn the rapid weekly payment into a string rounded to the nearest penny andthen  print 
print("Rapid Weekly Payment: " + str(round(rapid_weekly_pmt,2))) 

"""
Part 2: Exchange Rates 
This program incorporates a designed class that takes the excahnge rate and uses it in a method function to convert one currency to another 
using the data from the Bank of Canada csv file 
"""
#tstablish ExcahngeRates class that takes the file from canvas [must be converted to TYPE: .csv]
class ExchangeRates:
     def __init__(self, BankOfCanadaExchangeRates1):
          #store the name of the csv file from canvas into class memory 
          self.BankOfCanadaExchnageRates1 = BankOfCanadaExchangeRates1
          #define conversion method formula 
     def convert (self, usd_to_cad_amt, cad_to_usd_amt):
          #store variable converting USD amount to CAD 
          self.usd_to_cad_amt = usd_to_cad_amt
          #store variable converting CAD amount to USD 
          self.cad_to_usd_amt = cad_to_usd_amt
          #Open the BankOfCanadaExcahngeRates1 file in read only mode "r"= read only mode 
          exchage_rate_file = open(self.BankOfCanadaExchnageRates1, "r")
          #read all the lines in the .csv and store them in variable rate_data for memory 
          rate_data = exchage_rate_file.readlines()
          #close the file to ensure program does not continue to read while running 
          exchage_rate_file.close()
          #retrieve the last line in the file 
          latest_rate = rate_data [-1]
          #seperate each currency value of the last line using a comma 
          info = latest_rate.split(",")
          #retrieve the last value in the row which represents the USD/CAD rate, becuase it is a decimal change the syntax to float 
          rate = float(info[-2])
          #store USD to CAD forumla in variable 
          from_usd_to_cad = rate * usd_to_cad_amt #multiply USD --> CAD
          #store CAD to USD forumla in another variable 
          from_cad_to_usd = cad_to_usd_amt/rate #divide by rate CAD-->USD
          #return both results to the main program
          return (from_usd_to_cad, from_cad_to_usd)
#Ask user to input the number they want to convert from USD to CAD
#Chanage syntax to a float since input default as string 
usd_to_cad_amt = float(input ("Enter the amount you want to convert from USD to CAD: "))
#Ask user to input the number they want to convert from CAD to USD 
cad_to_usd_amt = float(input ("Enter the amount you want to convert from CAD to USD: "))
#create exchange object out of ExchangeRate class 
exchange = ExchangeRates ("BankOfCanadaExchangeRates1.csv")
#calling on the function 
from_usd_to_cad, from_cad_to_usd = exchange.convert(usd_to_cad_amt, cad_to_usd_amt)
#Convert the USD to CAD conversion results to a string after rounding to the nearest penny and print final result 
print("USD to CAD: "+ str(round(from_usd_to_cad,2)))
#Convert the CAD to USD conversion results to a string after rounding to the nearest penny and print final result 
print("CAD to USD: "+ str(round(from_cad_to_usd,2)))

"""
References:
Bank of Canada. (2024). Bank of Canada Daily Exchange Rates [Data file]. 
Retrieved from the CSV file provided on Canvas for FINE 3300 Assignment 1.

To learn unfamiliar syntax geeksforgeeks.org Python Tutorial Dictonary used
https://www.geeksforgeeks.org/python/python-programming-language-tutorial/
"""
