from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference
from app.setting import settings
from app.routes.products import product_router

app = FastAPI(
    tittle=settings.APP_NAME,
    version=settings.APP_VERSION,
    docs_url=settings.DOC_URL,
    redoc_url=settings.REDOC_URL
)
app.include_router(product_router)
# @app.get("/")
# def hello(max_price: Optional[int] = None,min_price: Optional[int] = None):
#     return {
#         "message": "Hello, World!","max_price": max_price, "min_price": min_price
#     }

# @app.get("/")
# def hello(x_test: Optional[str] = Header(None)):
#     if x_test == None:
#         return{"success": False, "message": "Header 'x-test' is missing"}
   
#     elif  x_test != "tes":
#         raise HTTPException(
#             status_code= HTTP_400_BAD_REQUEST,
#             detail="Invalid header value"
#         )
#     return {
#         "message": "Hello, World!","x-test": x_test
#     }


# # @app.post("/",response_model=User)
# # def create_user(user: User):
# #     return user

@app.get("/scalar", include_in_schema=False)
async def scalar_html():
    if app.openapi_url is None:
        raise ValueError("OpenAPI schema is not available.")
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )


# # @app.get("/")
# # def hello():
# #     return{
# #         "message": "Hello, World!"
# #     }

# # @app.get("/scalar", include_in_schema= False)
# # async def scalar_html():
# #     if app.openapi_url is None:
# #         raise ValueError ("OpenAPI schema is not available.")
# #     return get_scalar_api_reference(
# #         openapi_url=app.openapi_url,
# #         title=app.title,)


