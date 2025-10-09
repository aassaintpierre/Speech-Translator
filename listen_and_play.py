import socket
import threading
from queue import Queue
from dataclasses import dataclass, field
import sounddevice as sd
import argparse
import logging

logger = logging.getLogger(__name__)


@dataclass
class ListenAndPlayArguments:
    """Arguments for listen and play functionality"""
    
    send_rate: int = field(default=16000, metadata={"help": "In Hz. Default is 16000."})
    recv_rate: int = field(default=16000, metadata={"help": "In Hz. Default is 16000."})
    list_play_chunk_size: int = field(
        default=1024,
        metadata={"help": "The size of data chunks (in bytes). Default is 1024."},
    )
    host: str = field(
        default="localhost",
        metadata={
            "help": "The hostname or IP address for listening and playing. Default is 'localhost'."
        },
    )
    send_port: int = field(
        default=8000,
        metadata={"help": "The network port for sending data. Default is 8000."},
    )
    recv_port: int = field(
        default=8001,
        metadata={"help": "The network port for receiving data. Default is 8001."},
    )


def listen_and_play(
    send_rate=16000,
    recv_rate=16000,
    list_play_chunk_size=1024,
    host="localhost",
    send_port=8000,
    recv_port=8001,
):
    """Listen to microphone and play audio from socket connection"""
    
    try:
        send_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        send_socket.connect((host, send_port))
        logger.info(f"Connected to send socket {host}:{send_port}")

        recv_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        recv_socket.connect((host, recv_port))
        logger.info(f"Connected to receive socket {host}:{recv_port}")

        print("Recording and streaming...")

        stop_event = threading.Event()
        recv_queue = Queue()
        send_queue = Queue()

        def callback_recv(outdata, frames, time, status):
            """Callback for receiving audio data"""
            if not recv_queue.empty():
                data = recv_queue.get()
                outdata[: len(data)] = data
                outdata[len(data) :] = b"\x00" * (len(outdata) - len(data))
            else:
                outdata[:] = b"\x00" * len(outdata)

        def callback_send(indata, frames, time, status):
            """Callback for sending audio data"""
            if recv_queue.empty():
                data = bytes(indata)
                send_queue.put(data)

        def send(stop_event, send_queue):
            """Send audio data to server"""
            while not stop_event.is_set():
                try:
                    data = send_queue.get(timeout=1.0)
                    send_socket.sendall(data)
                except:
                    continue

        def recv(stop_event, recv_queue):
            """Receive audio data from server"""
            def receive_full_chunk(conn, chunk_size):
                data = b""
                while len(data) < chunk_size:
                    packet = conn.recv(chunk_size - len(data))
                    if not packet:
                        return None  # Connection has been closed
                    data += packet
                return data

            while not stop_event.is_set():
                try:
                    data = receive_full_chunk(recv_socket, list_play_chunk_size * 2)
                    if data:
                        recv_queue.put(data)
                except:
                    continue

        # Start audio streams
        send_stream = sd.RawInputStream(
            samplerate=send_rate,
            channels=1,
            dtype="int16",
            blocksize=list_play_chunk_size,
            callback=callback_send,
        )
        recv_stream = sd.RawOutputStream(
            samplerate=recv_rate,
            channels=1,
            dtype="int16",
            blocksize=list_play_chunk_size,
            callback=callback_recv,
        )
        
        threading.Thread(target=send_stream.start).start()
        threading.Thread(target=recv_stream.start).start()

        # Start network threads
        send_thread = threading.Thread(target=send, args=(stop_event, send_queue))
        send_thread.start()
        recv_thread = threading.Thread(target=recv, args=(stop_event, recv_queue))
        recv_thread.start()

        input("Press Enter to stop...")

    except KeyboardInterrupt:
        print("Finished streaming.")
    except Exception as e:
        logger.error(f"Error in listen_and_play: {e}")
    finally:
        stop_event.set()
        # Shutdown sockets to allow threads to continue
        try:
            recv_socket.shutdown(socket.SHUT_RDWR)
        except:
            pass
        try:
            send_socket.shutdown(socket.SHUT_RDWR)
        except:
            pass
        
        recv_thread.join()
        send_thread.join()
        send_socket.close()
        recv_socket.close()
        print("Connection closed.")


def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(description="Listen and Play Audio Client")
    
    parser.add_argument("--send-rate", type=int, default=16000,
                       help="Sample rate for sending audio (Hz)")
    parser.add_argument("--recv-rate", type=int, default=16000,
                       help="Sample rate for receiving audio (Hz)")
    parser.add_argument("--list-play-chunk-size", type=int, default=1024,
                       help="Size of data chunks (bytes)")
    parser.add_argument("--host", default="localhost",
                       help="Hostname or IP address")
    parser.add_argument("--send-port", type=int, default=8000,
                       help="Port for sending data")
    parser.add_argument("--recv-port", type=int, default=8001,
                       help="Port for receiving data")
    
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_arguments()
    listen_and_play(**vars(args))