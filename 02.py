from pydantic import BaseModel , model_validator , computed_field


class SignUpValidation(BaseModel):
    password: str
    confirmPassword: str

    @model_validator(mode="after")
    def password_match(self) -> Self:
        if self.password != self.confirmPassword:
            raise ValueError("password and confirm password not match")
        return self


class Products(BaseModel):
    price: float
    quantity: int

    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.quantity

# input = {"password":"abc","confirmPassword":"abc"}
# sign = SignUpValidation(**input)

# print(sign)
input = {"price":12.6,"quantity":2}
p = Products(**input)
print(p)