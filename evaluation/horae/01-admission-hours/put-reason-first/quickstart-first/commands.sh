python3 -m venv .venv
. .venv/bin/activate
python -c "import urllib.request; urllib.request.urlretrieve('file:///dev/shm/horae-01c-runtime.JJBOs3/downloads/mplpb-native.zip', 'mplpb-native.zip')"
python -m zipfile -e mplpb-native.zip mplpb-native
python -m pip install --no-index mplpb-native/combined_mplpb-2.1.0rc1-py3-none-any.whl
mplpb-combined write demo-ledger --title "Museum hours" --scope "museum hours" --body "Name: Riverside Museum

Opening time: 09:00."
mplpb-combined ask demo-ledger "What time does Riverside Museum open?"
mplpb-combined ask demo-ledger "When does Riverside Museum close?" --record-id DOC-0001 --field "Closing time"
