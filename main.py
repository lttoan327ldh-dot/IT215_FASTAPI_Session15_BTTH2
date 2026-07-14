from database import engine, Base
import models

Base.metadata.create_all(bind=engine)

print("Đã tạo xong các bảng cho Hospital DB.")
