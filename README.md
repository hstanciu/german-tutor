Streamlit serves the page on port 8501 by default, so open http://localhost:8501 in your browser.

You have to start it with Streamlit, not plain Python:

bash
streamlit run main.py

If you ran it with python main.py, it prints a warning and no page is served. With uv, use uv run streamlit run main.py.

When it starts correctly, the terminal shows something like:

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501

It usually opens the browser for you.

Common variations:

Port 8501 already in use, or you want another port: streamlit run main.py --server.port 8080
Running on a cloud VM (e.g., the Oracle one): use an SSH tunnel from your laptop, ssh -L 8501:localhost:8501 ubuntu@<vm-ip>, then open http://localhost:8501 locally. Alternatively, start it with --server.address 0.0.0.0 and open port 8501 in the firewall, but then anyone with the IP can reach it.
Running in Docker: start Streamlit with --server.address 0.0.0.0 and publish the port with -p 8501:8501.
Running in a notebook (Colab or Kaggle): there's no localhost access, so you need a tunnel, e.g. cloudflared tunnel --url http://localhost:8501, which gives you a public URL.

Streamlit reruns the script every time you save the file, so you can keep the browser tab open and click Rerun (or turn on "Always rerun") while you edit.