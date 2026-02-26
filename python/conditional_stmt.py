# sql=False
# excel=False
# powerbi=False
# python=True
# if sql and excel and powerbi and python:
#     print("Become a data anlaytics")
# elif sql:
#     print("sql developer")
# elif excel:
#     print("excel developer")
# elif powerbi:
#     print("power bi developer")
# elif python:
#     print("python developer")
# else:
#     print("non it developer")
# 

# 1 .if else stmt 
# is_profile_public=False
# if is_profile_public:
#     print("follow directly")
# else:
#     print("send follow request")

# job application
# is_selected=False
# is_rejected=False
# is_on_hold=True
# if is_selected:
#     print("send offer letter")
# elif is_on_hold:
#       print("wait for further updates")
# elif is_rejected:
#     print("rejecting a mail")
# else:
#     print("keep applying")


# is_acccount_private=False
# are_friends=True
# allow_everyone=False
# if is_acccount_private:
#     if are_friends:
#         print("can send  a message")
#     else:
#         print("can't send a message")
# else:
#     if allow_everyone:
#             print("everyone can send a message")
#     else:
#             print("only frnd can send")


# 1.credit card scenario 
limit=int(input("enter the credit card limit:"))
spending=int(input("enter the spending amount:"))
due=int(input("enter the previous due amount:"))
limit=limit-due
if spending>limit:
    print("u r spending is above the limit plz check the limit")
    print(f"u r limit is available {limit}")
else:
    due=due+spending
    limit=limit-spending
    print(f"your spendings is {spending}")
    print(f"Due amount to Pay {due}")
    print(f"Available Limit {limit}")
    pay=int(input("Enter the you Want to Pay: "))
    if pay<due :
        due=due-pay
        limit=limit+pay
        print(f"Due Remaining: {due}")
        print(f"Available Limit {limit}")
    else:
        print("incorrect amount plz check and pay")


