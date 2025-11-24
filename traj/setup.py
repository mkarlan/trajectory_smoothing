from setuptools import setup
from setuptools.command.develop import develop
from setuptools.command.install import install
from pathlib import Path
import shutil

def create_symlink():
    """Create symlink for editable install compatibility with upstream.
    Only needed for development installs, not production."""
    setup_dir = Path(__file__).parent
    symlink_path = setup_dir / 'trajectory_smoothing'
    target_path = setup_dir / 'src' / 'traj'

    # Remove existing symlink if it exists
    if symlink_path.is_symlink():
        symlink_path.unlink()

    # Create symlink (only if it doesn't exist as a real directory)
    if not symlink_path.exists():
        try:
            symlink_path.symlink_to(target_path)
        except OSError:
            pass  # Silently fail if symlink can't be created

def cleanup_build_dirs():
    """Remove temporary build directories created during installation."""
    setup_dir = Path(__file__).parent
    for dir_name in ['build', 'dist']:
        build_dir = setup_dir / dir_name
        if build_dir.exists() and build_dir.is_dir():
            try:
                shutil.rmtree(build_dir)
            except OSError:
                pass  # Silently fail if cleanup can't be done

class PostDevelop(develop):
    """Post-installation hook for development mode (editable installs)"""
    def run(self):
        develop.run(self)
        create_symlink()
        cleanup_build_dirs()

class PostInstall(install):
    """Post-installation hook for production installs"""
    def run(self):
        install.run(self)
        cleanup_build_dirs()

setup(
    name='trajectory_smoothing',
    version='0.0.1',
    description='Python library for trajectory manipulation',
    author='Jon Binney',
    author_email='jon.binney@gmail.com',
    license='Apache 2.0',
    packages=['trajectory_smoothing'],
    package_dir={'trajectory_smoothing': 'src/traj'},
    cmdclass={
        'develop': PostDevelop,
        'install': PostInstall,
    },
    install_requires=[
        'numpy>=1.20.0',
        'matplotlib>=3.3.0',
        'sympy>=1.7.0',
        'python-dotenv>=0.19.0',
    ],
    python_requires='>=3.7',
)
