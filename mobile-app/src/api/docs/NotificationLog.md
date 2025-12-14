
# NotificationLog

Serializer for NotificationLog model.

## Properties

Name | Type
------------ | -------------
`id` | number
`notificationType` | [NotificationTypeEnum](NotificationTypeEnum.md)
`notificationTypeDisplay` | string
`title` | string
`body` | string
`data` | any
`status` | [NotificationLogStatusEnum](NotificationLogStatusEnum.md)
`statusDisplay` | string
`sentAt` | Date

## Example

```typescript
import type { NotificationLog } from ''

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "notificationType": null,
  "notificationTypeDisplay": null,
  "title": null,
  "body": null,
  "data": null,
  "status": null,
  "statusDisplay": null,
  "sentAt": null,
} satisfies NotificationLog

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as NotificationLog
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


