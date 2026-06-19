from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime, timezone

Base = declarative_base()

class ResearchTopic(Base):
    __tablename__ = "research_topics"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    
    papers = relationship("Paper", back_populates="topic")
    hypotheses = relationship("Hypothesis", back_populates="topic")
    experiments = relationship("Experiment", back_populates="topic")

class Paper(Base):
    __tablename__ = "papers"
    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("research_topics.id"))
    title = Column(String)
    authors = Column(String)
    abstract = Column(Text)
    url = Column(String)
    year = Column(Integer)
    summary = Column(Text) # Summarized by Paper Reading Agent
    
    topic = relationship("ResearchTopic", back_populates="papers")

class Hypothesis(Base):
    __tablename__ = "hypotheses"
    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("research_topics.id"))
    content = Column(Text)
    rationale = Column(Text)
    
    topic = relationship("ResearchTopic", back_populates="hypotheses")
    experiments = relationship("Experiment", back_populates="hypothesis")

class Experiment(Base):
    __tablename__ = "experiments"
    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("research_topics.id"))
    hypothesis_id = Column(Integer, ForeignKey("hypotheses.id"))
    code = Column(Text)
    status = Column(String) # pending, running, success, failed
    metrics = Column(JSON)
    logs = Column(Text)
    reflection = Column(Text) # Reflection by Evaluation Agent
    
    topic = relationship("ResearchTopic", back_populates="experiments")
    hypothesis = relationship("Hypothesis", back_populates="experiments")
