async function downloadMedia() {

    const url = document.getElementById("urlInput").value

    const result = document.getElementById("result")

    const skeleton = document.getElementById("skeleton")

    const content = document.getElementById("content")

    result.classList.remove("hidden")

    skeleton.style.display = "flex"

    content.style.display = "none"

    const response = await fetch(
        `/api/download?url=${encodeURIComponent(url)}`
    )

    const data = await response.json()

    console.log(data)

    if (data.status) {

        skeleton.style.display = "none"

        content.style.display = "block"

        document.getElementById("thumbnail")
            .src = data.thumbnail

        document.getElementById("title")
            .innerText = data.title

        document.getElementById("uploader")
            .innerText = "Uploader: " + data.uploader

        document.getElementById("platform")
            .innerText = "Platform: " + data.platform

        const downloadBtn = document.getElementById("downloadBtn")

        downloadBtn.href = data.download_url

        downloadBtn.setAttribute(
            "download",
            data.title + ".mp4"
        )

    } else {

        skeleton.style.display = "none"

        alert(data.message)
    }
}