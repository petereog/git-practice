#!/usr/bin/env python3
"""
Portfolio Website Backend Script
Handles data processing, file management, and utilities
"""

import json
import os
from datetime import datetime
from pathlib import Path


class PortfolioManager:
    """Manages portfolio data and projects"""
    
    def __init__(self):
        self.data_dir = Path('data')
        self.create_data_directory()
    
    def create_data_directory(self):
        """Create data directory if it doesn't exist"""
        self.data_dir.mkdir(exist_ok=True)
        print(f"✓ Data directory ready: {self.data_dir}")
    
    def save_project(self, name, description, url, tech_stack):
        """Save a project to the portfolio"""
        project = {
            'name': name,
            'description': description,
            'url': url,
            'tech_stack': tech_stack,
            'created_at': datetime.now().isoformat()
        }
        
        file_path = self.data_dir / f"{name.lower().replace(' ', '_')}.json"
        with open(file_path, 'w') as f:
            json.dump(project, f, indent=2)
        
        print(f"✓ Project '{name}' saved successfully")
        return project
    
    def load_projects(self):
        """Load all projects from data directory"""
        projects = []
        for json_file in self.data_dir.glob('*.json'):
            with open(json_file, 'r') as f:
                projects.append(json.load(f))
        return projects
    
    def save_contact_message(self, name, email, message):
        """Save contact form submissions"""
        contact = {
            'name': name,
            'email': email,
            'message': message,
            'timestamp': datetime.now().isoformat()
        }
        
        messages_file = self.data_dir / 'messages.json'
        messages = []
        
        if messages_file.exists():
            with open(messages_file, 'r') as f:
                messages = json.load(f)
        
        messages.append(contact)
        
        with open(messages_file, 'w') as f:
            json.dump(messages, f, indent=2)
        
        print(f"✓ Message from {name} saved successfully")
        return contact


class DataAnalyzer:
    """Analyze portfolio statistics"""
    
    @staticmethod
    def count_projects(projects):
        """Count total projects"""
        return len(projects)
    
    @staticmethod
    def get_tech_statistics(projects):
        """Get statistics about technologies used"""
        tech_count = {}
        for project in projects:
            for tech in project.get('tech_stack', []):
                tech_count[tech] = tech_count.get(tech, 0) + 1
        return tech_count
    
    @staticmethod
    def print_statistics(projects):
        """Print portfolio statistics"""
        print("\n" + "="*50)
        print("PORTFOLIO STATISTICS")
        print("="*50)
        print(f"Total Projects: {DataAnalyzer.count_projects(projects)}")
        
        tech_stats = DataAnalyzer.get_tech_statistics(projects)
        if tech_stats:
            print(f"Technologies Used: {', '.join(tech_stats.keys())}")
            print("\nTechnology Frequency:")
            for tech, count in sorted(tech_stats.items(), key=lambda x: x[1], reverse=True):
                print(f"  • {tech}: {count}")
        print("="*50 + "\n")


def main():
    """Main function to demonstrate portfolio manager"""
    print("🚀 Portfolio Website Backend\n")
    
    # Initialize portfolio manager
    manager = PortfolioManager()
    
    # Sample projects
    sample_projects = [
        {
            'name': 'E-Commerce Platform',
            'description': 'Full-stack e-commerce solution with payment integration',
            'url': 'https://example.com/ecommerce',
            'tech_stack': ['Python', 'Django', 'React', 'PostgreSQL']
        },
        {
            'name': 'Analytics Dashboard',
            'description': 'Real-time data visualization dashboard',
            'url': 'https://example.com/analytics',
            'tech_stack': ['Python', 'Flask', 'React', 'Chart.js']
        },
        {
            'name': 'Mobile App',
            'description': 'Cross-platform mobile application',
            'url': 'https://example.com/mobile',
            'tech_stack': ['React Native', 'JavaScript', 'Firebase']
        }
    ]
    
    # Save sample projects
    print("Saving sample projects...")
    for project in sample_projects:
        manager.save_project(
            project['name'],
            project['description'],
            project['url'],
            project['tech_stack']
        )
    
    # Load and display projects
    projects = manager.load_projects()
    
    # Display statistics
    DataAnalyzer.print_statistics(projects)
    
    # Save a sample contact message
    print("Saving sample contact message...")
    manager.save_contact_message(
        "John Doe",
        "john@example.com",
        "Great portfolio! I'd like to discuss a project."
    )
    
    print("✓ All operations completed successfully!")


if __name__ == '__main__':
    main()
