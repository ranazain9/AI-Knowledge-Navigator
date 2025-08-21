from backend import database, models

print("Creating tables...")
models.Base.metadata.create_all(bind=database.engine)
print("Done ✅")
