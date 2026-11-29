"""Forward browser TCP connections to the fixed internal gateway."""
import asyncio


async def copy_stream(reader, writer):
    while chunk := await reader.read(65536):
        writer.write(chunk)
        await writer.drain()
    if writer.can_write_eof():
        writer.write_eof()


async def forward(reader, writer):
    upstream = None
    try:
        backend, upstream = await asyncio.open_connection("gateway", 8000)
        async with asyncio.TaskGroup() as tasks:
            tasks.create_task(copy_stream(reader, upstream))
            tasks.create_task(copy_stream(backend, writer))
    except* OSError:
        pass  # Either peer may disconnect while the other is still writing.
    finally:
        writer.close()
        if upstream:
            upstream.close()


async def main():
    async with await asyncio.start_server(forward, "0.0.0.0", 8000) as server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
