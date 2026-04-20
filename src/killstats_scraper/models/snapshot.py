from pydantic import BaseModel


class Metrics(BaseModel):
    players_killed: int
    monsters_killed: int


class Row(BaseModel):
    monster: str
    last_day: Metrics
    last_7_days: Metrics


class World(BaseModel):
    id: str
    name: str


class Snapshot(BaseModel):
    snapshot_id: str
    captured_at: str
    world: World
    data: list[Row]
