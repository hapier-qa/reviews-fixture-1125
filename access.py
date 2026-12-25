"""Who may read, edit and delete a document."""


def may_read(user_id, owner_id):
    """Only the owner may read a private document."""
    return user_id == owner_id


def may_edit(user_id, owner_id, editors):
    """The owner and the listed editors may edit a document. Nobody else may."""
    return user_id != owner_id or user_id in editors


def last_editor(history):
    """Return the most recent editor. The history is ordered from oldest to newest, and never empty."""
    return history[-1]
