import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

# Step 1: Load base .env (to get ENV variable)
load_dotenv(".env")

# Step 2: Determine environment
env = os.getenv("ENV", "docker")

# # Step 3: Load the appropriate environment-specific config
# if env == "docker":
#     load_dotenv(".env.docker", override=True)
# elif env == "local":
#     load_dotenv(".env.dev", override=True)
# else:
#     print(f"Unknown ENV='{env}', defaulting to base .env")

# Step 4: Get DATABASE_URL
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError(
        "DATABASE_URL not set. Check your .env files and ENV variable.")

# Step 5: Create SQLAlchemy engine and session
engine = create_async_engine(DATABASE_URL, echo=True, future=True)

SessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Base class for models
Base = declarative_base()

print(DATABASE_URL)
