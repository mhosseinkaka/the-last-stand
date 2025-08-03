from rest_framework.exceptions import APIException



class PhoneNumberAlreadyExists(APIException):
    status_code = 400
    default_code = "phone_already_exists"
    default_detail = "The PhoneNumber exists!"






class InternationalCodeAlreadyExists(APIException):
    status_code = 400
    default_code = "InternationalCode_already_exists"
    default_detail = "The InternationalCode exists!"

    
