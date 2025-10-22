from fastapi import FastAPI, Depends, HTTPException, status, Query
from typing import Optional
from sqlmodel import Session
from fastapi.middleware.cors import CORSMiddleware
