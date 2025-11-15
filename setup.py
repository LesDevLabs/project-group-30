from setuptools import find_packages, setup

setup(
    name="assistant-bot-G30",
    version="0.8.6",
    author="Group 30 (2025)",
    author_email="lestyshchenko@gmail.com, sagepol@gmail.com, 444ten@gmail.com, koliaepov@gmail.com, valerian.demichev@gmail.com, 3t.zarudenska@gmail.com",
    description="Консольний асистент-бот для управління контактами та нотатками з підтримкою тегів, пошуку та різних форматів збереження",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/LesDevLabs/project-group-30",
    packages=[
        "cli",
        "handlers",
        "models",
        "repositories",
        "search",
        "storage",
        "utils",
    ],
    py_modules=["main"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business",
        "Topic :: Utilities",
        "Environment :: Console",
    ],
    keywords="contact-manager, notes, cli, assistant, contacts, birthday-reminder, tags",
    python_requires=">=3.8",
    install_requires=[
        "colorama>=0.4.6",
        "rich>=13.0.0",
        "prompt_toolkit>=3.0.0",
    ],
    entry_points={
        "console_scripts": [
            "assistant-bot-G30=main:main",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/LesDevLabs/project-group-30/issues",
        "Source": "https://github.com/LesDevLabs/project-group-30",
    },
)
