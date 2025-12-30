from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import registry, relationship, Session

# Database connection
engine = create_engine(
    "postgresql+psycopg2://postgres:Datascientist%402024@localhost/project_tracker", echo=True
)

mapper_registry = registry()
Base = mapper_registry.generate_base()

class Container(Base):
    __tablename__ = 'containers'
    
    container_id = Column(Integer, primary_key=True)
    name = Column(String(length=50), nullable=False)
    
    # Relationship: One container can have multiple projects
    projects = relationship("Project", back_populates="container", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Container(container_id={self.container_id}, name='{self.name}')>"

class Project(Base):
    __tablename__ = 'projects'
    
    project_id = Column(Integer, primary_key=True)
    title = Column(String(length=50))
    container_id = Column(Integer, ForeignKey('containers.container_id'), nullable=False)
    
    # Relationship: Each project belongs to one container
    container = relationship("Container", back_populates="projects")
    tasks = relationship("Task", back_populates="project", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Project(project_id={self.project_id}, title='{self.title}')>"

class Task(Base):
    __tablename__ = 'tasks'
    
    task_id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey('projects.project_id'), nullable=False)
    description = Column(String(length=50))
    
    project = relationship("Project", back_populates="tasks")

    def __repr__(self):
        return f"<Task(task_id={self.task_id}, description='{self.description}')>"

# Create tables
Base.metadata.create_all(engine)

# Function to add new containers, projects, and tasks
def add_project_with_task(container_name, project_title, task_description):
    with Session(engine) as session:
        # Get or create the container
        container = session.query(Container).filter_by(name=container_name).first()
        if not container:
            container = Container(name=container_name)
            session.add(container)
            session.flush()  # Get container_id

        # Create a project inside the container
        project = Project(title=project_title, container_id=container.container_id)
        session.add(project)
        session.flush()

        # Add a task to the project
        task = Task(description=task_description, project_id=project.project_id)
        session.add(task)
        
        # Commit the session
        session.commit()

        print(f"Container: {container}")
        print(f"Project: {project}")
        print(f"Task: {task}")

# Example usage
add_project_with_task("Work Projects", "Prepare Report", "Gather data and analyze trends")
add_project_with_task("Home Projects", "Clean House", "Vacuum the living room")
