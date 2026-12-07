import types
from organizer import org_move,get_category

def make_args(dry_run):
    return types.SimpleNamespace(dry_run=dry_run)

def test_dry_run_does_note_move_files(tmp_path):
    f=tmp_path/"a.txt"
    f.write_text("hello")

    org_move(tmp_path,make_args(dry_run=True))

    assert f.exists()
    assert f.read_text()=="hello"
    assert not(tmp_path/"文档").exists()
    assert not(tmp_path/"文档"/"a.txt").exists()


def test_duplicate_name_becomes_a_1(tmp_path):
    src=tmp_path/"a.txt"
    src.write_text("new")

    target_dir=tmp_path/"文档"
    target_dir.mkdir()
    (target_dir/"a.txt").write_text("old")

    org_move(tmp_path,make_args(dry_run=False))

    assert(target_dir/"a.txt").read_text()=="old"

    assert(target_dir/"a_1.txt").read_text()=="new"

    assert not src.exists()

def test_no_extension_goes_to_other(tmp_path):
    assert get_category("")=="其他"

    f=tmp_path/"README"
    f.write_text("x")

    org_move(tmp_path,make_args(dry_run=False))

    assert(tmp_path/"其他"/"README").exists()
    assert not f.exists()