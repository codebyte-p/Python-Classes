{{/*LOA Log Channel is loa-logs*/}}
{{$loaRole := 1585251980056592455}}
{{$logChannel := 1585253685976498216}}

{{$args := parseArgs 1 "Please provide a reason! Usage: `??loa <reason>`" (carg "string" "reason")}}
{{$reason := $args.Get 0}}

{{addRoleID $loaRole}}

{{$embed := cembed
  "title" "LOA Started"
  "color" 0xFEE75C
  "description" (printf "**Staff:** %s (%s)\n**Reason:** %s\n**Started:** <t:%d:F>" .User.Mention .User.String $reason currentTime.Unix)
  "footer" (sdict "text" (printf "ID: %d" .User.ID))
}}
{{sendMessage $logChannel $embed}}

{{$dmEmbed := cembed
  "title" "LOA Logged"
  "color" 0xFEE75C
  "description" (printf "Your LOA has been logged and the **On LOA** role has been applied.\n**Reason:** %s\n\nRun `??endloa` in <#%d> when you return." $reason .Channel.ID)
}}
{{sendDM $dmEmbed}}
{{deleteTrigger 1}}