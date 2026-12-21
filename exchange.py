"""Single-process, simulated authorizations only. Caller identity is assumed."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Quest:
    buyer: str
    skill: str
    units: int
    cents: int
    parent: str | None = None


@dataclass(frozen=True)
class Offer:
    owner: str
    skill: str
    limit: int
    evidence: str


class Board:
    def __init__(self):
        self.jobs, self.offers, self.awards = {}, {}, {}
        self.events = []

    def post(self, actor, key, job):
        if (actor != job.buyer or not actor or not key or not job.skill or key in self.jobs
                or type(job.units) != int or type(job.cents) != int
                or min(job.units, job.cents) <= 0):
            raise ValueError("Invalid demand or buyer")
        # Parents must already exist and cannot be changed, so cycles are impossible.
        if job.parent is not None:
            parent = self.jobs.get(job.parent)
            reserved = sum(j.cents for j in self.jobs.values() if j.parent == job.parent)
            if not parent or parent.buyer != actor or reserved + job.cents > parent.cents or job.parent in self.awards:
                raise ValueError("Invalid parent or insufficient simulated funding")
        self.jobs[key] = job
        self.events.append(("post", actor, key, job))

    def offer(self, actor, key, offer):
        if (not key or key in self.offers or not actor or offer.owner != actor or not offer.skill
                or not offer.evidence.strip() or type(offer.limit) != int or offer.limit <= 0):
            raise ValueError("Invalid offer")
        self.offers[key] = offer
        self.events.append(("offer", actor, key, offer))

    def award(self, actor, key, source):
        job, offer = self.jobs[key], self.offers[source]
        used = sum(self.jobs[k].units for k, v in self.awards.items() if v == source)
        if (key in self.awards or actor != job.buyer or job.skill != offer.skill
                or used + job.units > offer.limit or any(j.parent == key for j in self.jobs.values())):
            raise ValueError("Unauthorized, duplicate, non-leaf or excessive award")
        self.awards[key] = source
        self.events.append(("award", actor, key, source))


if __name__ == "__main__":
    board = Board()
    board.post("lab", "replay", Quest("lab", "research", 1, 1000))
    board.post("lab", "trial", Quest("lab", "cpu", 5, 500, "replay"))
    board.offer("volunteer", "local", Offer("volunteer", "cpu", 5, "demo evidence"))
    board.award("lab", "trial", "local")
    for event in board.events:
        print(event)
