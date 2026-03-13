# app/infrastructure/api/routes/courses.py
# Rutas para la gestión de cursos.

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import joinedload

from ....application.use_cases.enroll_user import EnrollUserUseCase
from ...persistence.sql_unit_of_work import SqlUnitOfWork
from ..dependencies import get_current_user
from ....domain.entities.user import User
from ...persistence.database import get_db
from ...persistence.models.course import CourseModel
from ...persistence.models.lesson import LessonModel
from ..schemas.course import CourseSchema, CourseCreate
from ..schemas.lesson import LessonSchema

router = APIRouter()

@router.post("", response_model=CourseSchema, status_code=status.HTTP_201_CREATED)
async def create_course(
    course_data: CourseCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Crea un nuevo curso (solo administradores)."""
    # Aquí puedes agregar validación de rol de administrador si lo necesitas
    try:
        new_course = CourseModel(
            title=course_data.title,
            description=course_data.description,
            thumbnail_url=course_data.thumbnail_url,
            content=course_data.content,
        )
        db.add(new_course)
        await db.commit()

        # Volver a cargar el curso con sus lecciones (aunque esté vacío)
        stmt = (
            select(CourseModel)
            .options(joinedload(CourseModel.lessons))
            .where(CourseModel.id == new_course.id)
        )
        result = await db.execute(stmt)
        course = result.unique().scalar_one()
        return course
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=400, detail=f"Error creating course: {str(e)}")


@router.put("/{course_id}", response_model=CourseSchema)
async def update_course(
    course_id: int,
    course_data: CourseCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Actualiza un curso existente."""
    try:
        stmt = select(CourseModel).options(joinedload(CourseModel.lessons)).where(CourseModel.id == course_id)
        result = await db.execute(stmt)
        course = result.unique().scalar_one_or_none()
        
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        
        course.title = course_data.title
        course.description = course_data.description
        course.thumbnail_url = course_data.thumbnail_url
        course.content = course_data.content
        await db.commit()
        # Las lecciones ya se cargaron con joinedload; devolvemos la entidad directamente
        return course
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=400, detail=f"Error updating course: {str(e)}")


@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_course(
    course_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Elimina un curso."""
    try:
        stmt = select(CourseModel).where(CourseModel.id == course_id)
        result = await db.execute(stmt)
        course = result.scalar_one_or_none()
        
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        
        await db.delete(course)
        await db.commit()
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=400, detail=f"Error deleting course: {str(e)}")


@router.post("/{course_id}/enroll")
async def enroll_in_course(
    course_id: int,
    current_user: User = Depends(get_current_user)
):
    uow = SqlUnitOfWork()
    use_case = EnrollUserUseCase(uow)
    try:
        await use_case.execute(user_id=current_user.id, course_id=course_id)
        return {"message": f"User {current_user.username} enrolled in course {course_id}"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=List[CourseSchema])
async def list_courses(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Obtiene la lista de cursos con sus lecciones (si existen). Requiere usuario autenticado."""
    stmt = select(CourseModel).options(joinedload(CourseModel.lessons))
    result = await db.execute(stmt)
    courses = result.unique().scalars().all()  # unique() es necesario con joinedload de colecciones
    # FastAPI + Pydantic v2 soportan from_attributes; usamos schema con from_attributes
    return courses


@router.get("/{course_id}", response_model=CourseSchema)
async def get_course(
    course_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    stmt = select(CourseModel).options(joinedload(CourseModel.lessons)).where(CourseModel.id == course_id)
    result = await db.execute(stmt)
    course = result.unique().scalar_one_or_none()  # unique() es necesario con joinedload de colecciones
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@router.get("/{course_id}/lessons", response_model=List[LessonSchema])
async def get_course_lessons(
    course_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    stmt = select(LessonModel).where(LessonModel.course_id == course_id)
    result = await db.execute(stmt)
    lessons = result.scalars().all()
    return lessons
