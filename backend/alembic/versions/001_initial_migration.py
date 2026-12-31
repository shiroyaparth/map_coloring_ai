"""Initial migration creating users, maps, games, leaderboard, statistics tables.

Revision ID: 001_initial_migration
Revises: 
Create Date: 2026-07-25
"""

from alembic import op
import sqlalchemy as sa

revision = '001_initial_migration'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Users table
    op.create_table(
        'users',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('username', sa.String(length=50), nullable=False),
        sa.Column('email', sa.String(length=100), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email'),
        sa.UniqueConstraint('username')
    )
    op.create_index(op.f('ix_users_email'), 'users', ['email'], unique=True)
    op.create_index(op.f('ix_users_username'), 'users', ['username'], unique=True)

    # Maps table
    op.create_table(
        'maps',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('seed_points', sa.Integer(), nullable=False),
        sa.Column('difficulty', sa.String(length=20), nullable=False),
        sa.Column('region_count', sa.Integer(), nullable=False),
        sa.Column('map_data', sa.JSON(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )

    # Games table
    op.create_table(
        'games',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('user_id', sa.String(length=36), nullable=True),
        sa.Column('map_id', sa.String(length=36), nullable=True),
        sa.Column('mode', sa.String(length=20), nullable=False),
        sa.Column('winner', sa.String(length=20), nullable=False),
        sa.Column('moves', sa.Integer(), nullable=False),
        sa.Column('solve_time_seconds', sa.Float(), nullable=False),
        sa.Column('completed', sa.Boolean(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['map_id'], ['maps.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # Leaderboard table
    op.create_table(
        'leaderboard',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('game_id', sa.String(length=36), nullable=True),
        sa.Column('user_id', sa.String(length=36), nullable=True),
        sa.Column('player_name', sa.String(length=50), nullable=False),
        sa.Column('mode', sa.String(length=20), nullable=False),
        sa.Column('difficulty', sa.String(length=20), nullable=False),
        sa.Column('solve_time_seconds', sa.Float(), nullable=False),
        sa.Column('moves', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['game_id'], ['games.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # Statistics table
    op.create_table(
        'statistics',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('total_maps_generated', sa.Integer(), nullable=False),
        sa.Column('total_games_played', sa.Integer(), nullable=False),
        sa.Column('human_wins', sa.Integer(), nullable=False),
        sa.Column('ai_wins', sa.Integer(), nullable=False),
        sa.Column('avg_ai_time', sa.Float(), nullable=False),
        sa.Column('avg_human_time', sa.Float(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    op.drop_table('statistics')
    op.drop_table('leaderboard')
    op.drop_table('games')
    op.drop_table('maps')
    op.drop_index(op.f('ix_users_username'), table_name='users')
    op.drop_index(op.f('ix_users_email'), table_name='users')
    op.drop_table('users')
