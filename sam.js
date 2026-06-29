/*$(document).ready(function () {

    $('.text').textillate({
        loop: true,
        sync: true,

        in: {
            effect: "bounceIn",
        },

        out: {
            effect: "bounceOut",
        }

    });

    // waves
    var siriWave = new SiriWave({
        container: document.getElementById("siri-container"),
        width: 800,
        height: 200,
        style: "ios9",
        color: "#1c0098",
        amplitude: 1,
        speed: 0.1,
        autostart: true
    });

    // text animation testing #1 3 20:24

    $('.siri-message').textillate({
        loop: true,
        sync: true,

        in: {
            effect: "flash",
            shuffle: true,
        },

        out: {
            effect: "fadeOut",
            shuffle: true,
        }

    });

    // mic button function
    $('#MicBtn').click(function () {
        $("#oval").attr("hidden", "true");
        $("#SiriWave").removeAttr("hidden");
        eel.allCommands()();
    });

    function doc_keyUp(e) {
        // this would test for whichever key is 40 (down arrow) and the ctrl key at the same time

        if (e.key === "j" && e.metaKey) {
            eel.playAssistantSound()
            $("#oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);
            eel.allCommands()()
        }
    }
    document.addEventListener('keyup', doc_keyUp, false);

});*/